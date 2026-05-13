from pathlib import Path
import os


def candidate_env_paths(path):
    requested_path = Path(path)

    if requested_path.is_absolute():
        return [requested_path]

    module_dir = Path(__file__).resolve().parent

    return [
        Path.cwd() / requested_path,
        module_dir / requested_path,
        module_dir.parent / requested_path,
    ]


def load_local_env(path=".env"):
    env_path = next(
        (candidate for candidate in candidate_env_paths(path) if candidate.exists()),
        None,
    )

    if env_path is None:
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()

        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")

        if key and key not in os.environ:
            os.environ[key] = value


def int_from_env(name, default):
    value = os.getenv(name)

    if value is None:
        return default

    try:
        return int(value)
    except ValueError as error:
        raise ValueError(f"{name} deve ser um número inteiro.") from error
