"""ArcGIS Pro toolbox for municipal property clipping."""
import os
import re
import uuid
import arcpy

FIELD = 'MUNICNAME'

class Toolbox:
    def __init__(self):
        self.label = 'Municipal Property Tools V4.0'
        self.alias = 'municipalpropertyv40'
        self.tools = [ClipProperties, BatchClipProperties, CleanAndCountProperties]

class ClipProperties:
    def __init__(self):
        self.label = 'Clip Properties by Municipality'
        self.description = 'Select a municipality by name and clip property features.'
        self.canRunInBackground = False
        self._source = None
        self._names = []
        self._error = None

    def getParameterInfo(self):
        def param(label, name, datatype, kind='Required', direction='Input'):
            return arcpy.Parameter(displayName=label, name=name, datatype=datatype,
                                   parameterType=kind, direction=direction)
        boundaries = param('Municipal boundaries', 'boundaries', 'DEFeatureClass')
        properties = param('Property features', 'properties', 'DEFeatureClass')
        municipality = param('Select municipality', 'municipality', 'GPString')
        municipality.filter.type = 'ValueList'
        municipality.filter.list = []
        folder = param('Output folder', 'output_folder', 'DEFolder')
        output = param('Clipped properties', 'clipped_properties', 'DEFeatureClass', 'Derived', 'Output')
        return [boundaries, properties, municipality, folder, output]

    def isLicensed(self):
        return True

    def updateParameters(self, parameters):
        source = parameters[0].valueAsText
        if source != self._source:
            self._source = source
            self._names = []
            self._error = None
            if source and arcpy.Exists(source):
                try:
                    field = next((f.name for f in arcpy.ListFields(source)
                                  if f.name.upper() == FIELD), None)
                    if not field:
                        raise ValueError('MUNICNAME field not found.')
                    with arcpy.da.SearchCursor(source, [field]) as rows:
                        self._names = sorted({r[0] for r in rows if r[0] and str(r[0]).strip()}, key=str.casefold)
                    if not self._names:
                        self._error = 'No municipality names found.'
                except Exception as exc:
                    self._error = str(exc)
            parameters[2].filter.list = self._names
            if parameters[2].valueAsText not in self._names:
                parameters[2].value = None
        return

    def updateMessages(self, parameters):
        if self._error:
            parameters[0].setErrorMessage(self._error)
        for p in parameters[:2]:
            if p.valueAsText and arcpy.Exists(p.valueAsText):
                if arcpy.Describe(p.valueAsText).shapeType != 'Polygon':
                    p.setErrorMessage('A polygon feature class is required.')
        return

    def execute(self, parameters, messages):
        boundaries, properties, name, folder = [p.valueAsText for p in parameters[:4]]
        field = next((f.name for f in arcpy.ListFields(boundaries) if f.name.upper() == FIELD), None)
        if not field:
            raise arcpy.ExecuteError('MUNICNAME field not found.')
        sql = arcpy.AddFieldDelimiters(boundaries, field) + " = '" + name.replace("'", "''") + "'"
        stem = re.sub(r'[^\w-]+', '_', name, flags=re.UNICODE).strip('_') or 'Municipality'
        output = os.path.join(folder, stem + '_Properties_Clip.shp')
        if arcpy.Exists(output) or os.path.exists(output):
            arcpy.AddError('Output already exists. Choose another folder or rename the existing output: ' + output)
            raise arcpy.ExecuteError
        layer = 'municipality_' + uuid.uuid4().hex
        try:
            arcpy.management.MakeFeatureLayer(boundaries, layer, sql)
            count = int(arcpy.management.GetCount(layer)[0])
            if not count:
                arcpy.AddError('No matching municipality boundary found.')
                raise arcpy.ExecuteError
            if count > 1:
                arcpy.AddWarning(f'{count} boundary records match this name; all will be used for clipping. Verify that they represent the intended municipality.')
            arcpy.AddMessage('Clipping properties for ' + name)
            with arcpy.EnvManager(overwriteOutput=False, extent=None):
                arcpy.analysis.Clip(properties, layer, output)
            total = int(arcpy.management.GetCount(output)[0])
            arcpy.AddMessage(f'Output property features: {total:,}')
            arcpy.AddMessage('Saved to: ' + output)
            arcpy.SetParameterAsText(4, output)
        finally:
            if arcpy.Exists(layer):
                arcpy.management.Delete(layer)


class BatchClipProperties:
    def __init__(self):
        self.label = 'Batch Clip Multiple Municipalities'
        self.description = 'Clip properties into separate shapefiles for selected or all municipalities.'
        self.canRunInBackground = False
        self._source = None
        self._names = []
        self._error = None

    def getParameterInfo(self):
        def param(label, name, datatype, kind='Required', direction='Input', multi=False):
            return arcpy.Parameter(displayName=label, name=name, datatype=datatype,
                parameterType=kind, direction=direction, multiValue=multi)
        boundaries = param('Municipal boundaries', 'boundaries', 'DEFeatureClass')
        properties = param('Property features', 'properties', 'DEFeatureClass')
        all_names = param('Process all municipalities', 'all_municipalities', 'GPBoolean')
        all_names.value = False
        names = param('Select municipalities', 'municipalities', 'GPString', 'Optional', multi=True)
        names.filter.type = 'ValueList'
        names.filter.list = []
        folder = param('Output folder', 'output_folder', 'DEFolder')
        outputs = param('Clipped properties', 'outputs', 'DEFeatureClass', 'Derived', 'Output', True)
        return [boundaries, properties, all_names, names, folder, outputs]

    def isLicensed(self):
        return True

    def updateParameters(self, parameters):
        source = parameters[0].valueAsText
        if source and (source != self._source or not parameters[3].filter.list):
            try:
                self._names = self.read_names(source)
                parameters[3].filter.list = self._names
                self._source = source
                self._error = None
            except Exception as exc:
                self._error = str(exc)
        elif not source and self._source is not None:
            self._source = None
            self._names = []
            parameters[3].filter.list = []
        parameters[3].enabled = (parameters[2].valueAsText or '').lower() != 'true'

    @staticmethod
    def selected_names(parameter):
        # ArcGIS serializes multivalue strings as semicolon-separated text.
        return [v.strip().strip("'") if v.strip().startswith("'") and v.strip().endswith("'") else v.strip()
                for v in (parameter.valueAsText or '').split(';') if v.strip()]

    @staticmethod
    def read_names(source):
        field = next((f.name for f in arcpy.ListFields(source) if f.name.upper() == FIELD), None)
        if not field:
            raise ValueError('MUNICNAME field not found.')
        with arcpy.da.SearchCursor(source, [field]) as rows:
            names = sorted({r[0] for r in rows if r[0] and str(r[0]).strip()}, key=str.casefold)
        if not names:
            raise ValueError('No municipality names found.')
        return names

    def updateMessages(self, parameters):
        if self._error:
            parameters[0].setErrorMessage(self._error)
        for p in parameters[:2]:
            if p.valueAsText and arcpy.Exists(p.valueAsText):
                if arcpy.Describe(p.valueAsText).shapeType != 'Polygon':
                    p.setErrorMessage('A polygon feature class is required.')
        # Leave the ValueList membership validation to ArcGIS Pro.
        # Required selection is checked at execution time.

    def execute(self, parameters, messages):
        import csv
        from datetime import datetime
        boundaries = parameters[0].valueAsText
        properties = parameters[1].valueAsText
        folder = parameters[4].valueAsText
        available = self.read_names(boundaries)
        if (parameters[2].valueAsText or '').lower() == 'true':
            names = available
        else:
            names = list(dict.fromkeys(self.selected_names(parameters[3])))
        if not names or any(n not in available for n in names):
            arcpy.AddError('Select valid municipality names from the input boundaries.')
            raise arcpy.ExecuteError
        field = next(f.name for f in arcpy.ListFields(boundaries) if f.name.upper() == FIELD)
        field_sql = arcpy.AddFieldDelimiters(boundaries, field)
        report = os.path.join(folder, 'Batch_Clip_Report_' + datetime.now().strftime('%Y%m%d_%H%M%S') + '_' + uuid.uuid4().hex[:8] + '.csv')
        outputs = []
        totals = {'SUCCESS': 0, 'SKIPPED': 0, 'FAILED': 0}
        used = set()
        arcpy.SetProgressor('step', 'Clipping municipalities', 0, len(names), 1)
        try:
            with open(report, 'x', newline='', encoding='utf-8-sig') as handle:
                writer = csv.writer(handle)
                writer.writerow(['Municipality', 'Status', 'Feature_count', 'Output', 'Message'])
                for name in names:
                    arcpy.SetProgressorLabel('Processing ' + name)
                    stem = re.sub(r'[^\w-]+', '_', name).strip('_') or 'Municipality'
                    filename = stem + '_Properties_Clip.shp'
                    if filename.casefold() in used:
                        filename = stem + '_' + uuid.uuid4().hex[:8] + '_Properties_Clip.shp'
                    used.add(filename.casefold())
                    output = os.path.join(folder, filename)
                    layer = 'municipality_' + uuid.uuid4().hex
                    status, count, note = 'FAILED', '', ''
                    try:
                        if arcpy.Exists(output) or os.path.exists(output):
                            status, note = 'SKIPPED', 'Output already exists; not overwritten.'
                            arcpy.AddWarning(name + ': ' + note)
                        else:
                            sql = field_sql + " = '" + name.replace("'", "''") + "'"
                            arcpy.management.MakeFeatureLayer(boundaries, layer, sql)
                            matches = int(arcpy.management.GetCount(layer)[0])
                            if not matches:
                                raise ValueError('No matching boundary.')
                            if matches > 1:
                                arcpy.AddWarning(f'{name}: {matches} matching boundary records; clipping against all.')
                            with arcpy.EnvManager(overwriteOutput=False, extent=None):
                                arcpy.analysis.Clip(properties, layer, output)
                            count = int(arcpy.management.GetCount(output)[0])
                            status = 'SUCCESS'
                            outputs.append(output)
                            arcpy.AddMessage(f'{name}: {count:,} output features')
                    except Exception as exc:
                        note = str(exc) + ' ' + arcpy.GetMessages(2)
                        arcpy.AddWarning(name + ': ' + note)
                    finally:
                        try:
                            if arcpy.Exists(layer):
                                arcpy.management.Delete(layer)
                        except Exception as exc:
                            arcpy.AddWarning('Temporary layer cleanup: ' + str(exc))
                        totals[status] += 1
                        writer.writerow([name, status, count, output, note])
                        handle.flush()
                        arcpy.SetProgressorPosition()
        finally:
            arcpy.ResetProgressor()
        parameters[5].values = outputs
        arcpy.AddMessage(f"Completed: {totals['SUCCESS']}; skipped: {totals['SKIPPED']}; failed: {totals['FAILED']}")
        arcpy.AddMessage('CSV report: ' + report)
        if totals['FAILED']:
            arcpy.AddWarning('Some municipalities failed. Review the CSV report and check for incomplete output files before retrying.')
            if not outputs:
                arcpy.AddError('No new outputs were successfully created and at least one clip failed.')
                raise arcpy.ExecuteError


class CleanAndCountProperties(BatchClipProperties):
    def __init__(self):
        super().__init__()
        self.label = 'Extract Clean and Count Properties'
        self.description = 'Clip, clean, count and generate CSV and Excel reports.'

    def execute(self, parameters, messages):
        import csv
        try:
            import openpyxl
        except ImportError:
            arcpy.AddError("Excel reporting requires openpyxl in the active ArcGIS Pro Python environment.")
            raise arcpy.ExecuteError
        from collections import Counter
        from datetime import datetime
        boundaries, properties = [p.valueAsText for p in parameters[:2]]
        folder = parameters[4].valueAsText
        available = self.read_names(boundaries)
        names = available if (parameters[2].valueAsText or '').lower() == 'true' else list(dict.fromkeys(self.selected_names(parameters[3])))
        if not names or any(n not in available for n in names):
            arcpy.AddError('Select valid municipality names.')
            raise arcpy.ExecuteError
        fields = {f.name.upper(): f.name for f in arcpy.ListFields(properties)}
        if not {'LAND_DESCR', 'RDS_NUMBER'}.issubset(fields):
            arcpy.AddError('Property input must contain LAND_DESCR and RDS_NUMBER.')
            raise arcpy.ExecuteError
        tag = datetime.now().strftime('%Y%m%d_%H%M%S') + '_' + uuid.uuid4().hex[:8]
        report = os.path.join(folder, 'Cleaning_Report_' + tag + '.csv')
        qa = os.path.join(folder, 'RDS_QA_' + tag + '.csv')
        outputs = []
        failed = 0
        used = set()
        arcpy.SetProgressor('step', 'Cleaning municipalities', 0, len(names), 1)
        try:
            with open(report, 'x', newline='', encoding='utf-8-sig') as rf, open(qa, 'x', newline='', encoding='utf-8-sig') as qf:
                writer, qw = csv.writer(rf), csv.writer(qf)
                writer.writerow(['Municipality','Original_Count','Unapproved_Count','Unregistered_Count','Excluded_Count','Cleaned_Count','Unique_RDS_Count','Duplicate_RDS_Count','Missing_RDS_Count','Duplicate_RDS_Groups','Status','Output','Message'])
                qw.writerow(['Municipality','Issue','RDS_NUMBER','Occurrences','Extra_Occurrences'])
                for name in names:
                    arcpy.SetProgressorLabel('Processing ' + name)
                    stem = re.sub(r'[^\w-]+', '_', name).strip('_') or 'Municipality'
                    if stem.casefold() in used:
                        stem += '_' + uuid.uuid4().hex[:8]
                    used.add(stem.casefold())
                    output = os.path.join(folder, stem + '_Properties_Clean.shp')
                    layer = 'municipality_' + uuid.uuid4().hex
                    temp = os.path.join(arcpy.env.scratchGDB, 'clip_' + uuid.uuid4().hex)
                    try:
                        if arcpy.Exists(output) or os.path.exists(output):
                            writer.writerow([name] + ['']*9 + ['SKIPPED',output,'Output exists; not overwritten.'])
                            arcpy.AddWarning(name + ': output exists; skipped.')
                            continue
                        sql = arcpy.AddFieldDelimiters(boundaries, FIELD) + " = '" + name.replace("'", "''") + "'"
                        arcpy.management.MakeFeatureLayer(boundaries, layer, sql)
                        if not int(arcpy.management.GetCount(layer)[0]):
                            raise ValueError('No matching boundary.')
                        with arcpy.EnvManager(overwriteOutput=False, extent=None):
                            arcpy.analysis.Clip(properties, layer, temp)
                            original = int(arcpy.management.GetCount(temp)[0])
                            unapproved = unregistered = excluded = missing = 0
                            counts = Counter()
                            # Only the temporary clipped copy is edited.
                            with arcpy.da.UpdateCursor(temp, ['LAND_DESCR','RDS_NUMBER']) as cursor:
                                for desc, rds in cursor:
                                    text = str(desc or '').casefold()
                                    a, b = 'unapprov' in text, 'unreg' in text
                                    unapproved += int(a)
                                    unregistered += int(b)
                                    if a or b:
                                        excluded += 1
                                        cursor.deleteRow()
                                    else:
                                        key = '' if rds is None else str(rds).strip().upper()
                                        if key:
                                            counts[key] += 1
                                        else:
                                            missing += 1
                            cleaned = int(arcpy.management.GetCount(temp)[0])
                            unique = len(counts)
                            duplicates = sum(n-1 for n in counts.values())
                            groups = sum(n>1 for n in counts.values())
                            if original != cleaned + excluded or cleaned != unique + duplicates + missing:
                                raise ValueError('QA count reconciliation failed.')
                            arcpy.management.CopyFeatures(temp, output)
                        for key, n in sorted(counts.items()):
                            if n > 1:
                                qw.writerow([name,'DUPLICATE',key,n,n-1])
                        if missing:
                            qw.writerow([name,'MISSING','',missing,''])
                        writer.writerow([name,original,unapproved,unregistered,excluded,cleaned,unique,duplicates,missing,groups,'SUCCESS',output,''])
                        outputs.append(output)
                        arcpy.AddMessage(f'{name}: {original} original; {excluded} excluded; {cleaned} retained; {unique} unique RDS; {duplicates} extra duplicate records; {missing} missing.')
                    except Exception as exc:
                        failed += 1
                        writer.writerow([name] + ['']*9 + ['FAILED',output,str(exc)])
                        arcpy.AddWarning(name + ': ' + str(exc))
                    finally:
                        for item in (layer,temp):
                            try:
                                if arcpy.Exists(item):
                                    arcpy.management.Delete(item)
                            except Exception as exc:
                                arcpy.AddWarning('Temporary cleanup: ' + str(exc))
                        rf.flush()
                        qf.flush()
                        arcpy.SetProgressorPosition()
        finally:
            arcpy.ResetProgressor()
        parameters[5].values = outputs
        arcpy.AddMessage('Cleaning report: ' + report)
        arcpy.AddMessage('RDS QA report: ' + qa)
        workbook = os.path.join(folder, 'Municipal_Property_Report_' + tag + '.xlsx')
        try:
            build_excel(report, qa, workbook)
            arcpy.AddMessage('Excel report: ' + workbook)
        except Exception as exc:
            arcpy.AddError('Excel export failed; CSV reports and any shapefiles remain available: ' + str(exc))
            raise arcpy.ExecuteError
        if failed and not outputs:
            arcpy.AddError('No successful new outputs. Review the report.')
            raise arcpy.ExecuteError


def build_excel(report, qa, output):
    """Build a portable Excel report from the two CSVs produced by V3."""
    import csv
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.chart import BarChart, Reference
    from openpyxl.utils import get_column_letter
    with open(report, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    with open(qa, encoding='utf-8-sig', newline='') as f:
        details = list(csv.DictReader(f))
    wb = Workbook()
    dash = wb.active
    dash.title = 'Dashboard'
    summary = wb.create_sheet('Municipal Summary')
    cleaning = wb.create_sheet('Cleaning Statistics')
    dup = wb.create_sheet('Duplicate RDS')
    missing = wb.create_sheet('Missing RDS')
    checks = wb.create_sheet('QA Checks')
    def number(row, key):
        return int(row[key]) if row.get(key) not in (None, '') else None
    def append(ws, values):
        ws.append(values)
        # Treat source strings as literal text, never Excel formulas.
        for cell in ws[ws.max_row]:
            if isinstance(cell.value, str):
                cell.data_type = 's'
    keys = ['Original_Count','Unapproved_Count','Unregistered_Count','Excluded_Count','Cleaned_Count','Unique_RDS_Count','Duplicate_RDS_Count','Missing_RDS_Count','Duplicate_RDS_Groups']
    append(summary, ['Municipality'] + keys + ['Status','Output','Message'])
    append(cleaning, ['Municipality','Original','Unapproved','Unregistered','Both reasons','Excluded','Retained','Retention rate'])
    append(checks, ['Municipality','Extraction reconciliation','RDS reconciliation','Status'])
    append(dup, ['Municipality','RDS_NUMBER','Occurrences','Extra occurrences'])
    append(missing, ['Municipality','Missing RDS records'])
    for r in rows:
        append(summary, [r['Municipality']] + [number(r,k) for k in keys] + [r['Status'],r['Output'],r['Message']])
        if r['Status'] != 'SUCCESS':
            append(checks,[r['Municipality'],'NOT TESTED','NOT TESTED',r['Status']])
            continue
        o,a,b,e,c,u,d,m,g = [number(r,k) for k in keys]
        append(cleaning,[r['Municipality'],o,a,b,a+b-e,e,c,c/o if o else None])
        cleaning.cell(cleaning.max_row,8).number_format='0.00%'
        append(checks,[r['Municipality'],'PASS' if o==c+e else 'FAIL','PASS' if c==u+d+m else 'FAIL',r['Status']])
        append(missing,[r['Municipality'],m])
    for r in details:
        if r['Issue']=='DUPLICATE':
            append(dup,[r['Municipality'],r['RDS_NUMBER'],number(r,'Occurrences'),number(r,'Extra_Occurrences')])
    good=[r for r in rows if r['Status']=='SUCCESS']
    def total(k): return sum(number(r,k) for r in good)
    append(dash,['MUNICIPAL PROPERTY REPORT','Successful runs only'])
    append(dash,['Metric','Value'])
    for label,k in [('Original records','Original_Count'),('Excluded records','Excluded_Count'),('Cleaned records','Cleaned_Count'),('Unique RDS (sum per municipality)','Unique_RDS_Count'),('Extra duplicate records','Duplicate_RDS_Count'),('Missing RDS','Missing_RDS_Count')]:
        append(dash,[label,total(k)])
    append(dash,['Retention rate',total('Cleaned_Count')/total('Original_Count') if total('Original_Count') else None]); dash.cell(9,2).number_format='0.00%'
    append(dash,['Successful municipalities',len(good)])
    append(dash,['Skipped municipalities',sum(r['Status']=='SKIPPED' for r in rows)])
    append(dash,['Failed municipalities',sum(r['Status']=='FAILED' for r in rows)])
    append(dash,['Note','Unique RDS totals are sums of municipal counts, not globally distinct IDs.'])
    append(dash,['Note','Skipped and failed municipalities are excluded from totals.'])
    if good:
        chart=BarChart(); chart.title='Property counts by municipality'; chart.y_axis.title='Records'
        for col in (2,6,7): chart.add_data(Reference(summary,min_col=col,min_row=1,max_row=summary.max_row),titles_from_data=True)
        chart.set_categories(Reference(summary,min_col=1,min_row=2,max_row=summary.max_row)); chart.width=24; chart.height=12; dash.add_chart(chart,'D2')
        chart=BarChart(); chart.title='Exclusions by reason (may overlap)'; chart.y_axis.title='Records'
        chart.add_data(Reference(cleaning,min_col=3,max_col=4,min_row=1,max_row=cleaning.max_row),titles_from_data=True)
        chart.set_categories(Reference(cleaning,min_col=1,min_row=2,max_row=cleaning.max_row)); chart.width=24; chart.height=12; dash.add_chart(chart,'D26')
    for ws in wb:
        ws.sheet_view.showGridLines=False
        ws.freeze_panes='B2'
        if ws!=dash: ws.auto_filter.ref=ws.dimensions
        for cell in ws[1]:
            cell.fill=PatternFill('solid',fgColor='17365D'); cell.font=Font(color='FFFFFF',bold=True); cell.alignment=Alignment(wrap_text=True,vertical='center')
        ws.row_dimensions[1].height=34
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                if cell.row%2==0: cell.fill=PatternFill('solid',fgColor='EAF1F8')
                if isinstance(cell.value,int): cell.number_format='#,##0'
                if cell.value in ('PASS','SUCCESS'): cell.font=Font(color='167047',bold=True)
                if cell.value in ('FAIL','FAILED'): cell.font=Font(color='B42318',bold=True)
        for col in ws.columns:
            width=min(48,max(14,max(len(str(c.value or '')) for c in col)+2))
            ws.column_dimensions[get_column_letter(col[0].column)].width=width
    dash.column_dimensions['A'].width=40; dash.column_dimensions['B'].width=24
    for row in (13,14):
        dash.cell(row,2).alignment=Alignment(wrap_text=True); dash.row_dimensions[row].height=60
    wb.save(output)
