import cx_Freeze, sys

#como compilar essa bagaça
#entra na pasta onde está o setup.py (diretório) no terminal/console
#python setup.py build - cria a pasta build - entrar no diretório app primeiropython setup.py build
#python setup.py bdist_msi - cria um executável de instalação do exe
            
base = None

if sys.platform == 'win32':
    base = "Win32GUI"

bdist_msi_options = {"upgrade_code": "{96a99bac-52af-4019-9e94-3afcc9e1ad0c}"}

cx_Freeze.setup( 
    name="AstroTrader", 
    options={"build_exe": {"packages": ["os","sys","ctypes"], 
                           "include_files": ["favicon.ico","calculator.png", "PartidaNatalChart.svg"],
                           "include_msvcr": True,},
            "bdist_msi": bdist_msi_options}, 
                           
    version="3.2", 
    description="APOSTAS ASTROLOGICAS", 
    executables=[cx_Freeze.Executable("main.py", base=base, target_name="AstroTrader.exe", icon="favicon.ico",
                                      shortcut_name="AstroTrader v3.2", shortcut_dir="DesktopFolder",)] 
)