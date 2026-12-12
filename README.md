# PyRPL scope previews

These screenshots compare two independent GUI changes based on [PyRPL at 4c7f552](https://github.com/pyrpl-fpga/pyrpl/commit/4c7f5523e0e7cdbf05d1210653a5508182c8396c). All four show the same synthetic 4 kHz inputs in the simulated Red Pitaya scope.

| Standard PyRPL | States menu and collapse control |
| --- | --- |
| ![Upstream](scope-upstream.png) | ![Header](scope-header.png) |
| **Opt-in dark theme** | **Both changes** |
| ![Dark theme](scope-theme.png) | ![Together](scope-dark.png) |

The images were rendered using [preview.py](preview.py), Qt's offscreen platform and PyQt5 on Linux. To capture a view, run the script from a PyRPL source checkout with the application dependencies installed. Use the `gui/module-states` or `gui/dark-theme` branch to preview an individual change.

```sh
python /path/to/preview.py scope.png
PYRPL_THEME=dark python /path/to/preview.py scope-dark.png
```

The script selects simulated hardware and isolated temporary settings. These are examples of display behavior. No instrument data or user configurations are included.

[License](LICENSE)
