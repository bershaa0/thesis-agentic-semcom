from pathlib import Path
import runpy
import shutil
import subprocess

HERE = Path(__file__).parent


def test_generated_guestfish_reports_original_stderr(capsys):
    report = runpy.run_path(str(HERE / "run_fd001_v2_generated_lifecycle.py"))["report_guestfish_stderr"]
    guestfish = "/fixture/guestfish"
    report(subprocess.CalledProcessError(1, (guestfish,), stderr=b"kernel: Permission denied"), guestfish)
    assert capsys.readouterr().err == "guestfish exit 1 stderr:\nkernel: Permission denied\n"
    report(subprocess.CalledProcessError(1, ("/another/tool",), stderr=b"unrelated"), guestfish)
    assert capsys.readouterr().err == ""


def test_guestfish_shim_fails_closed_when_fixed_appliance_is_missing(tmp_path):
    shim = tmp_path / "fd001_v2_generated_guestfish.sh"
    shutil.copyfile(HERE / shim.name, shim).chmod(0o555)
    process = subprocess.run([shim, "--version"], capture_output=True, text=True, check=False)
    assert process.returncode == 126
    assert "README.fixed" in process.stderr
    assert process.stdout == ""
