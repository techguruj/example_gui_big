On Linux/Mac: 
python3 -m venv myenv
source myenv/bin/activate
source ......./pysidegui/bin/activate
__________________________

pyside6-uic widget.ui > widegt_ui.py
pyside6-rcc resources.qrc -o resources_rc.py

--------------------------
pyside6-designer widget.ui

------------------------
VSCode "QT for Python"
Designer path:
....../pysidegui/lib/python3.9/site-packages/PySide6/Designer.app/Contents/MacOS/Designer
others
....../pysidegui/bin/pyside6-linguist
-----------------------------