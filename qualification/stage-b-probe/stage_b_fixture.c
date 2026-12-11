#define _GNU_SOURCE
#include <errno.h>
#include <inttypes.h>
#include <linux/taskstats.h>
#include <pthread.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/prctl.h>
#include <sys/syscall.h>
#include <time.h>
#include <unistd.h>

#define BLOCK ((size_t)32 * 1024 * 1024)
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t ready = PTHREAD_COND_INITIALIZER;
static int leader_first, leave_leader;
static long page_size;
static volatile uint64_t burn_result;

static void die(const char *what)
{
    perror(what);
    _Exit(2);
}

static void check_pthread(int rc, const char *what)
{
    if (rc) {
        errno = rc;
        die(what);
    }
}

static uint64_t thread_ns(void)
{
    struct timespec t;
    if (clock_gettime(CLOCK_THREAD_CPUTIME_ID, &t))
        die("thread CPU clock");
    return (uint64_t)t.tv_sec * UINT64_C(1000000000) + (uint64_t)t.tv_nsec;
}

static void burn(void)
{
    uint64_t start = thread_ns(), x = 1;
    do {
        for (unsigned i = 0; i < 8192; ++i)
            x = x * UINT64_C(6364136223846793005) + 1;
        burn_result = x;
    } while (thread_ns() - start < UINT64_C(180000000));
}

static unsigned char *touch(void)
{
    size_t guard = (size_t)page_size;
    unsigned char *mapping = mmap(NULL, BLOCK + 2 * guard, PROT_NONE,
                                  MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (mapping == MAP_FAILED ||
        mprotect(mapping + guard, BLOCK, PROT_READ | PROT_WRITE))
        die("guarded allocation");
    volatile unsigned char *pages = mapping + guard;
    for (size_t offset = 0; offset < BLOCK; offset += guard)
        pages[offset] = (unsigned char)(1 + (offset / guard) % 251);
    return mapping;
}

static void wake_leader(void)
{
    check_pthread(pthread_mutex_lock(&lock), "lock");
    leave_leader = 1;
    check_pthread(pthread_cond_signal(&ready), "signal");
    check_pthread(pthread_mutex_unlock(&lock), "unlock");
}

static void command(char expected)
{
    int c = getchar();
    if (c != (unsigned char)expected || getchar() != '\n') {
        fprintf(stderr, "expected command %c\n", expected);
        _Exit(2);
    }
}

static void plateau(const char *phase, unsigned char *mapping)
{
    printf("{\"event\":\"%s\",\"address\":%" PRIuPTR ",\"bytes\":%zu}\n",
           phase, (uintptr_t)(mapping + page_size), BLOCK);
}

static void *worker(void *unused)
{
    (void)unused;
    if (prctl(PR_SET_NAME, "stageb-worker", 0L, 0L, 0L))
        die("set worker name");
    printf("{\"event\":\"ready\",\"tgid\":%ld,\"tid\":%ld,\"page\":%ld}\n",
           (long)getpid(), syscall(SYS_gettid), page_size);
    command('A');
    unsigned char *a = touch(), *b = NULL;
    burn();
    plateau("first", a);
    if (leader_first) {
        command('L');
        wake_leader();
        command('B');
        b = touch();
        burn();
        plateau("second", b);
    }
    command('R');
    size_t length = BLOCK + 2 * (size_t)page_size;
    if (munmap(a, length) || (b && munmap(b, length)))
        die("unmap");
    puts("{\"event\":\"released\"}");
    command('F');
    if (!leader_first)
        wake_leader();
    return NULL;
}

static void abi(void)
{
#define FIELD(member) printf(",\"%s\":%zu", #member, offsetof(struct taskstats, member))
    printf("{\"version\":%d,\"size\":%zu", TASKSTATS_VERSION, sizeof(struct taskstats));
    FIELD(ac_flag); FIELD(ac_exitcode); FIELD(ac_pid); FIELD(ac_ppid);
    FIELD(ac_uid); FIELD(ac_gid); FIELD(ac_btime64); FIELD(ac_tgid); FIELD(ac_comm);
    FIELD(ac_exe_dev); FIELD(ac_exe_inode); FIELD(ac_utime); FIELD(ac_stime); FIELD(hiwater_rss);
    puts("}");
#undef FIELD
}

int main(int argc, char **argv)
{
    if (argc == 2 && !strcmp(argv[1], "--abi")) {
        abi();
        return 0;
    }
    if (argc != 2 || (strcmp(argv[1], "normal") && strcmp(argv[1], "leader-first")))
        return 2;
    leader_first = !strcmp(argv[1], "leader-first");
    page_size = sysconf(_SC_PAGESIZE);
    if (page_size <= 0 || BLOCK % (size_t)page_size || setvbuf(stdout, NULL, _IOLBF, 0))
        return 2;
    if (prctl(PR_SET_NAME, "stageb-leader", 0L, 0L, 0L))
        die("set leader name");
    pthread_t tid;
    pthread_attr_t attr;
    check_pthread(pthread_attr_init(&attr), "attr");
    check_pthread(pthread_attr_setstacksize(&attr, 512 * 1024), "stack");
    check_pthread(pthread_create(&tid, &attr, worker, NULL), "thread");
    check_pthread(pthread_attr_destroy(&attr), "attr destroy");
    check_pthread(pthread_mutex_lock(&lock), "lock");
    while (!leave_leader)
        check_pthread(pthread_cond_wait(&ready, &lock), "wait");
    check_pthread(pthread_mutex_unlock(&lock), "unlock");
    if (leader_first)
        pthread_exit(NULL);
    check_pthread(pthread_join(tid, NULL), "join");
    return 0;
}
