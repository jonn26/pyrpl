"""Render the PyRPL scope with a simulated instrument and two synthetic traces."""

import argparse
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def render(output):
    import numpy as np

    from pyrpl import APP, Pyrpl

    def settle():
        for _ in range(6):
            APP.processEvents()

    instrument = Pyrpl(config="demo", hostname="_FAKE_", gui=True)
    window = instrument.widgets[0]
    try:
        for dock in window.dock_widgets.values():
            dock.hide()
        settle()
        dock = window.dock_widgets["scopes"]
        dock.show()
        dock.raise_()
        window.centralwidget.hide()
        window.resize(1340, 650)
        settle()
        scope = dock.widget.module_widgets[0]
        scope.module.duration = 1e-3
        settle()
        times = scope.module.times
        phase = 2 * np.pi * 4000 * times
        scope.display_curve([times, (0.72 * np.sin(phase), 0.48 * np.cos(phase))])
        scope.plot_item.setRange(xRange=(times[0], times[-1]), yRange=(-1, 1), padding=0)
        settle()
        window.timer_toolbar.stop()
        window.status_bar.setStyleSheet("")
        window.status_bar.showMessage("Simulated Red Pitaya · Synthetic 4 kHz quadrature signals")
        if not window.grab().save(str(output), "PNG"):
            raise OSError(f"Could not write {output}")
    finally:
        window.close()
        instrument._clear()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Output PNG file")
    args = parser.parse_args()
    if not Path("pyrpl/__init__.py").is_file():
        parser.error("Run from a PyRPL source checkout")
    sys.path.insert(0, os.getcwd())
    os.environ.update(
        QT_QPA_PLATFORM="offscreen",
        QT_SCALE_FACTOR="1",
        QT_ENABLE_HIGHDPI_SCALING="0",
        REDPITAYA_HOSTNAME="_FAKE_",
        PYRPL_AUTO_GUI_QT="0",
    )
    with TemporaryDirectory() as settings:
        os.environ["PYRPL_USER_DIR"] = settings
        render(args.output.resolve())
