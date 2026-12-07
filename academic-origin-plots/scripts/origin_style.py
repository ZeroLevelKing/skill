"""Small Origin-native helpers; no Python rendering backend."""
from pathlib import Path
import originpro as op

COLORS = ('#9B2226', '#285F8F', '#3F7C66', '#B38A35', '#715887')


def format_axes(layer, xlabel, ylabel, label_size=10):
    """Basic setup only; refine ticks, dimensions and typography in Origin."""
    layer.axis('x').title = xlabel
    layer.axis('y').title = ylabel
    for axis in ('x', 'y'):
        layer.set_int(f'{axis}.showgrids', 0)
        layer.set_int(f'{axis}.opposite', 1)
    for name in ('xb', 'yl', 'Legend'):
        label = layer.label(name)
        if label is not None:
            label.set_int('fsize', label_size if name != 'Legend' else label_size - 1)


def save_project(path):
    """Save the whole current project; graph-window files are not a substitute."""
    path = Path(path).resolve()
    if path.suffix.lower() != '.opju':
        raise ValueError('Full Origin project must use .opju')
    path.parent.mkdir(parents=True, exist_ok=True)
    if not op.save(str(path)) or not path.is_file() or path.stat().st_size == 0:
        raise RuntimeError(f'Origin project save failed: {path}')
    return path


def export_graph(graph, path, width=1800):
    """Export through Origin. Caller must choose appropriate publication settings."""
    path = Path(path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    result = graph.save_fig(str(path), width=width)
    if not result or not path.is_file() or path.stat().st_size == 0:
        raise RuntimeError(f'Origin graph export failed: {path}')
    return path


def open_project(path):
    """Open an existing Origin project only; never dispatch text via file association."""
    path = Path(path).resolve()
    if path.suffix.lower() not in {'.opju', '.opj'}:
        raise ValueError('Project open accepts only .opju/.opj; import text as worksheet data')
    if not path.is_file():
        raise FileNotFoundError(path)
    if not op.open(str(path)):
        raise RuntimeError(f'Origin project open failed: {path}')
    return True
