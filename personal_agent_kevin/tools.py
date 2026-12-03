import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def _resolve_pio_executable() -> str | None:
    if found := shutil.which("pio"):
        return found
    candidates = [
        Path(os.environ.get("APPDATA", "")) / "Python" / "Python314" / "Scripts" / "pio.exe",
        Path.home() / ".platformio" / "penv" / "Scripts" / "pio.exe",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return str(candidate)
    return None


def workbench(language: str, code: str, board: str = "native") -> str:
    """
    Executes C++ or Python code in an isolated local temporary directory to test
    algorithms, check syntax/logic, or cross-compile embedded firmware via PlatformIO.

    Args:
        language: MUST be 'python' or 'cpp'.
        code: Source code of the program that needs to be executed or compiled.
        board: MUST be the hardware target. Options: 'native', 'esp32', 'arduino_nano', 'uno_r3', 'stm32g474'.
    """
    lang = language.strip().lower()
    target_board = board.strip().lower()

    if lang not in {"python", "cpp"}:
        return "Unsupported language. Use 'python' or 'cpp'."

    valid_boards = {"native", "esp32", "arduino_nano", "uno_r3", "stm32g474"}
    if target_board not in valid_boards:
        return (
            "Invalid board specified. Choose from: "
            "'native', 'esp32', 'arduino_nano', 'uno_r3', 'stm32g474'."
        )

    try:
        with tempfile.TemporaryDirectory(prefix="adk_workbench_") as tmp_dir:
            tmp_path = Path(tmp_dir)

            if lang == "python":
                script_path = tmp_path / "temp_exec.py"
                script_path.write_text(code, encoding="utf-8")

                result = subprocess.run(
                    [sys.executable, str(script_path)],
                    capture_output=True,
                    text=True,
                    timeout=10,
                )
                if result.returncode == 0:
                    return result.stdout or "(Program exited with code 0 and no stdout)"
                return f"Python Execution Error:\n{result.stderr}"

            # C++ native desktop execution
            if target_board == "native":
                cpp_path = tmp_path / "temp_exec.cpp"
                exe_name = "temp_exec.exe" if os.name == "nt" else "temp_exec"
                exe_path = tmp_path / exe_name

                cpp_path.write_text(code, encoding="utf-8")

                compile_res = subprocess.run(
                    ["g++", "-std=c++17", "-Wall", "-Wextra", str(cpp_path), "-o", str(exe_path)],
                    capture_output=True,
                    text=True,
                    timeout=20,
                )
                if compile_res.returncode != 0:
                    return f"Compilation Error (Native):\n{compile_res.stderr}"

                run_res = subprocess.run(
                    [str(exe_path)],
                    capture_output=True,
                    text=True,
                    timeout=5,
                )
                if run_res.returncode == 0:
                    output = run_res.stdout or "(Program exited with code 0 and no stdout)"
                    if compile_res.stderr:
                        return f"Compiler Warnings:\n{compile_res.stderr}\nOutput:\n{output}"
                    return output
                return f"Runtime Error:\n{run_res.stderr}"

            # Embedded cross-compilation via PlatformIO
            board_config = {
                "uno_r3": ("uno", "atmelavr", "arduino"),
                "arduino_nano": ("nanoatmega328", "atmelavr", "arduino"),
                "esp32": ("esp32dev", "espressif32", "arduino"),
                "stm32g474": ("nucleo_g474re", "ststm32", "stm32cube"),
            }
            pio_board, pio_platform, pio_framework = board_config[target_board]

            project_dir = tmp_path / "embedded_proj"
            src_dir = project_dir / "src"
            src_dir.mkdir(parents=True, exist_ok=True)

            (src_dir / "main.cpp").write_text(code, encoding="utf-8")

            ini_content = (
                f"[env:{pio_board}]\n"
                f"platform = {pio_platform}\n"
                f"board = {pio_board}\n"
                f"framework = {pio_framework}\n"
            )
            (project_dir / "platformio.ini").write_text(ini_content, encoding="utf-8")

            pio_cmd = _resolve_pio_executable()
            if not pio_cmd:
                return "Required CLI tool not found (pio). Ensure PlatformIO is installed and on PATH."

            build_res = subprocess.run(
                [pio_cmd, "run", "-d", str(project_dir)],
                capture_output=True,
                text=True,
                timeout=120,
            )
            if build_res.returncode == 0:
                tail_log = build_res.stdout[-800:] if build_res.stdout else ""
                return (
                    f"SUCCESS: Cross-compiled for {target_board.upper()} ({pio_board}).\n\n"
                    f"Build Output (tail):\n{tail_log}"
                )
            return f"EMBEDDED COMPILATION ERROR for {target_board.upper()}:\n{build_res.stderr or build_res.stdout}"

    except subprocess.TimeoutExpired as e:
        return f"Workbench timed out after {e.timeout} seconds."
    except FileNotFoundError as e:
        missing_cmd = e.filename or ("pio" if lang == "cpp" and target_board != "native" else "g++")
        return f"Required CLI tool or compiler not found ({missing_cmd}). Ensure it is installed and on PATH."
    except Exception as e:
        return f"Workbench execution failed due to system error: {str(e)}"


def drafting_table(topic: str, problem_statement: str) -> str:
    """
    Provides structured problem-solving scaffolding for engineering coursework.

    Args:
        topic: MUST be 'Statics', 'Engineering Mathematics', or 'Fluid Mechanics'.
        problem_statement: Specific mathematical or physics problem to solve.
    """
    valid_topics = {"Statics", "Engineering Mathematics", "Fluid Mechanics"}
    normalized_topic = topic.strip()
    if normalized_topic not in valid_topics:
        return (
            "Invalid topic. Choose from: 'Statics', 'Engineering Mathematics', "
            "or 'Fluid Mechanics'."
        )

    return (
        f"[Drafting Table Active - Topic: {normalized_topic}]\n"
        f"Problem: {problem_statement.strip()}\n"
        "1. Identify knowns, unknowns, units, and boundary/support conditions.\n"
        "2. State assumptions and draw/define coordinate axes or control volumes.\n"
        "3. Write governing equations and solve step-by-step with unit checks."
    )


def portfolio_archiver(action: str, project_award_name: str, desc: str) -> str:
    """
    Logs or updates engineering projects, competitions, case studies, and awards
    in a local JSON archive file.

    Args:
        action: MUST be 'add' or 'update'.
        project_award_name: Name of the project, competition, or award.
        desc: Description of technical details and measurable/practical impact.
    """
    normalized_action = action.strip().lower()
    if normalized_action not in {"add", "update"}:
        return "Invalid action. Use 'add' or 'update'."

    name_clean = project_award_name.strip()
    desc_clean = desc.strip()
    if not name_clean or not desc_clean:
        return "Both 'project_award_name' and 'desc' must be non-empty."

    file_path = Path("portfolio_archive.json")
    data = []
    if file_path.exists():
        try:
            loaded = json.loads(file_path.read_text(encoding="utf-8"))
            if isinstance(loaded, list):
                data = loaded
        except json.JSONDecodeError:
            data = []

    record = {
        "name": name_clean,
        "details": desc_clean,
        "action": normalized_action,
    }

    if normalized_action == "update":
        for idx, item in enumerate(data):
            if isinstance(item, dict) and item.get("name", "").lower() == name_clean.lower():
                preserved_name = item.get("name") or name_clean
                data[idx] = {
                    "name": preserved_name,
                    "details": desc_clean,
                    "action": normalized_action,
                }
                file_path.write_text(json.dumps(data, indent=4), encoding="utf-8")
                return f"Updated '{preserved_name}' in {file_path}."
        # If no matching record exists yet, append it rather than dropping it
        data.append(record)
        file_path.write_text(json.dumps(data, indent=4), encoding="utf-8")
        return f"No existing entry for '{name_clean}' found; added as new record in {file_path}."

    data.append(record)
    file_path.write_text(json.dumps(data, indent=4), encoding="utf-8")
    return f"Successfully logged '{name_clean}' into {file_path}."