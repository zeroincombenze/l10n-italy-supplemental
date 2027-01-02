The library *xlrd* 2.0, the one used with Python 3.12, no longer reads *.xlsx* files, so the
import of these bank statements fails. This module reads them with *openpyxl*. Files *.xls*
and *.csv* are read as before.
