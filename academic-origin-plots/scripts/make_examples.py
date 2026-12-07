"""Origin-native synthetic curve; save and reopen the complete OPJU project."""
import argparse
import csv
import importlib.metadata
import json
from pathlib import Path
import sys

import originpro as op
from origin_style import COLORS, export_graph, format_axes, save_project, open_project


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    # A new directory prevents overwriting earlier figures or user projects.
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    report = {'status': 'FAILED', 'data_kind': 'synthetic demonstration only',
              'python': sys.executable, 'originpro': importlib.metadata.version('originpro')}
    x = [1., 2., 3., 4.]
    y = [1., 4., 9., 16.]
    try:
        # No attach(): this script owns its new automation instance.
        op.set_show(True)
        op.new()
        sheet = op.new_sheet('w', lname='Synthetic source data')
        sheet.from_list(0, x, lname='Input', units='a.u.')
        sheet.from_list(1, y, lname='Response', units='a.u.')
        book_name, sheet_name = sheet.get_book().name, sheet.name
        graph = op.new_graph(lname='Synthetic curve', template='line')
        graph_name = graph.name
        plot = graph[0].add_plot(sheet, coly=1, colx=0, type='line')
        plot.color = COLORS[0]
        graph[0].rescale()
        format_axes(graph[0], 'Input (a.u.)', 'Response (a.u.)')
        notes = op.new_notes('Provenance')
        notes.text = ('Synthetic demonstration only. y=x*x, four exact points. '
                      'No measurements, fit, uncertainty estimate or significance test. '
                      'Line joins points as a visual guide. Source script: make_examples.py.')
        with (out / 'synthetic-data.csv').open('w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['input_au', 'response_au'])
            writer.writerows(zip(x, y))
        graph.activate()
        export_graph(graph, out / 'synthetic-curve.png')
        # Export settings and all source/analysis objects are retained in OPJU.
        project = save_project(out / 'synthetic-project.opju')
        op.new()
        if not open_project(project):
            raise RuntimeError('Saved OPJU could not be reopened')
        reopened = op.find_sheet('w', f'[{book_name}]{sheet_name}')
        loaded_graph = op.find_graph(graph_name)
        if reopened is None or loaded_graph is None:
            raise RuntimeError('Workbook or graph missing after reopen')
        if reopened.to_list(0) != x or reopened.to_list(1) != y:
            raise RuntimeError('Source data changed after reopen')
        loaded_graph.activate()
        op.lt_exec('dataset skillcheckx=plotdata(1,X); dataset skillchecky=plotdata(1,Y);')
        px = [op.lt_float(f'skillcheckx[{i}]') for i in range(1, 5)]
        py = [op.lt_float(f'skillchecky[{i}]') for i in range(1, 5)]
        if px != x or py != y:
            raise RuntimeError('Reopened graph does not contain expected plot data')
        report.update(status='PASS', project=str(project), workbook=book_name,
                      graph=graph_name, source_data_reopened=True, plot_data_reopened=True)
    except Exception as error:
        report['error'] = repr(error)
        raise
    finally:
        (out / 'verification.json').write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        op.exit()  # Only the instance created by this script.
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
