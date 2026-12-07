from pathlib import Path

import nbformat
from ipykernel.inprocess.manager import InProcessKernelManager


def main():
    notebook_path = Path(__file__).resolve().parents[1] / "notebooks/environment_check.ipynb"
    notebook = nbformat.read(notebook_path, as_version=4)
    nbformat.validate(notebook)

    manager = InProcessKernelManager()
    manager.start_kernel()
    client = manager.client()
    client.start_channels()
    try:
        for cell in notebook.cells:
            if cell.cell_type != "code":
                continue
            client.execute(cell.source)
            reply = client.get_shell_msg(timeout=10)
            if reply["content"]["status"] != "ok":
                raise RuntimeError(reply["content"])
    finally:
        client.stop_channels()
        manager.shutdown_kernel()

    print("Notebook schema and in-process IPython kernel execution passed.")


if __name__ == "__main__":
    main()
