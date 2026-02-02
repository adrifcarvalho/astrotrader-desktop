import sys
import os.path

from PySide6.QtGui import QScreen, QColor, QPalette, QIcon, QFont
from PySide6.QtCore import Qt, QDate, QTime, Qt, QByteArray
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QRadioButton,
                               QLabel, QDateEdit, QTimeEdit, QPushButton, QComboBox, QLineEdit, QPlainTextEdit)
from PySide6.QtSvgWidgets import QSvgWidget

#modules for timezone
import geonamescache

#módulos do sistema
import models as m
import functions as f

#constantes
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable) # cx_Freeze frozen
else:
    BASE_DIR = os.path.dirname(os.path.realpath( __file__ )) # Other packers

geolocation = geonamescache.GeonamesCache()

class Color(QWidget):

    def __init__(self, color):
        super().__init__()
        self.setAutoFillBackground(True)
        
        palette = self.palette()
        palette.setColor(QPalette.Window, QColor(color))
        self.setPalette(palette)

# Subclass QMainWindow to customize your application's main window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
    
        # set the title
        self.setWindowTitle("AstroTrader")
        self.setBaseSize(1700,800) 
        self.setWindowIcon(QIcon('favicon.ico'))

        #label sem nada só para ocupar espaço
        self.LabelDummy = QLabel("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")
        self.LabelDummy.setVisible(False)

        #primeiro grupo de widgets do layout 1
        self.labelDate = QLabel('Informe a data e o horário do jogo')
        self.labelDate.setFont(QFont('Arial', 10))
        font = self.labelDate.font()
        font.setBold(True)
        self.labelDate.setFont(font)

        self.dateJogo  = QDateEdit(QDate.currentDate())
        self.dateJogo.setFont(QFont('Arial', 10))
        self.dateJogo.setCalendarPopup(True)
        self.dateJogo.setMaximumWidth(300)

        self.hourJogo = QTimeEdit(QTime.currentTime())        
        self.hourJogo.setFont(QFont('Arial', 10))
        self.hourJogo.setMaximumWidth(300)
        
        #ordem de seleção: país
        #cidade e fuso horário carregados de acordo com o país
        #latitude e longitude carregados automaticamente com a cidade
               
        #localizacao geografica
        self.labelLocation = QLabel("Localização geográfica")
        self.labelLocation.setFont(QFont('Arial', 10))
        font = self.labelLocation.font()
        font.setBold(True)
        self.labelLocation.setFont(font)

        self.labelCountry  = QLabel("País")        
        self.labelCountry.setFont(QFont('Arial', 10))

        self.comboCountry  = QComboBox()
        self.comboCountry.setFont(QFont('Arial', 10))
        self.comboCountry.isEditable = False
        self.comboCountry.setGeometry(200, 150, 120, 40) 
        self.comboCountry.setMaximumWidth(300)
        self.comboCountry.currentTextChanged.connect(self.comboCountryChanged)

        self.labelCity = QLabel("Cidade")
        self.labelCity.setFont(QFont('Arial', 10))

        self.comboCity = QComboBox()
        self.comboCity.setFont(QFont('Arial', 10))
        self.comboCity.isEditable = False     
        self.comboCity.setMaximumWidth(300)
        self.comboCity.currentIndexChanged.connect(self.comboCityChanged)

        #fuso horario
        self.labelTimezone = QLabel("Fuso horário")
        self.labelTimezone.setFont(QFont('Arial', 10))
        font = self.labelTimezone.font()
        font.setBold(True)
        self.labelTimezone.setFont(font)
        
        self.editTimezone = QLineEdit()
        self.editTimezone.setReadOnly(True)
        self.editTimezone.setFont(QFont('Arial', 10))
        self.editTimezone.setMaximumWidth(300)
         
        #latitude e longitude
        self.LabelCoordenadas = QLabel("Coordenadas")
        self.LabelCoordenadas.setFont(QFont('Arial', 10))
        font = self.LabelCoordenadas.font()
        font.setBold(True)
        self.LabelCoordenadas.setFont(font)

        self.labelLatitude = QLabel("Latitude")
        self.labelLatitude.setFont(QFont('Arial', 10))

        self.editLatitude  = QLineEdit()
        self.editLatitude.setReadOnly(False)
        self.editLatitude.setFont(QFont('Arial', 10))
        self.editLatitude.setMaximumWidth(300)

        self.labelLongitude = QLabel("Longitude")
        self.labelLongitude.setFont(QFont('Arial', 10))

        self.editLongitude  = QLineEdit()
        self.editLongitude.setReadOnly(False)
        self.editLongitude.setFont(QFont('Arial', 10))
        self.editLongitude.setMaximumWidth(300)

        btCalcula  = QPushButton("Calcular", self)
        btCalcula.setFont(QFont('Arial', 12))
        # setting geometry of button
        btCalcula.setGeometry(200, 150, 100, 30)
        # setting icon to the button
        myIMAGE = os.path.join( BASE_DIR, "calculator.png")
        btCalcula.setIcon(QIcon(myIMAGE))
        # adding action to a button
        btCalcula.clicked.connect(self.btClickButton)
        btCalcula.setMaximumWidth(300)
      
        self.radioTranspersonalPlanets = QRadioButton("Calcular planetas transpessoais")
        self.radioTranspersonalPlanets.planet = 'T'
        self.radioTranspersonalPlanets.setChecked(True)        
        self.radioTranspersonalPlanets.toggled.connect(self.onClickedRadio)

        self.radioPersonalPlanetsOnly = QRadioButton("Calcular somente planetas pessoais")
        self.radioPersonalPlanetsOnly.planet = 'P'
        self.radioPersonalPlanetsOnly.toggled.connect(self.onClickedRadio)

        self.labelCalcPlanet = QLabel('T')
        self.labelCalcPlanet.setVisible(False)

        # Convert SVG file to ReportLab Drawing object
        mySVG = os.path.join( BASE_DIR, "PartidaNatalChart.svg")
        self.svgIMG = QSvgWidget(mySVG)
        self.svgIMG.setMinimumWidth(600)
        self.svgIMG.setMaximumHeight(600)

        self.editResult = QPlainTextEdit()
        self.editResult.setFont(QFont('Arial', 10))
        self.editResult.verticalScrollBar().setValue(1) # or zero same
        self.editResult.setMinimumWidth(550)

        self.editAspectsMinimunOrb = QPlainTextEdit()
        self.editAspectsMinimunOrb.setFont(QFont('Arial', 10))
        self.editAspectsMinimunOrb.verticalScrollBar().setValue(1) # or zero same
        self.editAspectsMinimunOrb.setMinimumWidth(550)
        self.editAspectsMinimunOrb.setMaximumHeight(100)

        mainLayout = QHBoxLayout()
        mainLayout.setContentsMargins(1, 1, 1, 1)

        layoutLeft = QVBoxLayout()
        layoutLeftTop = QGridLayout()
        layoutLeftBottom = QVBoxLayout()

        layoutMiddle = QVBoxLayout()
        layoutRight = QVBoxLayout()
        layoutRightTop = QVBoxLayout()
        layoutRightBottom = QVBoxLayout()

        layoutLeftTop.addWidget(self.labelDate, 0,0,1,2)
        layoutLeftTop.addWidget(self.dateJogo, 1,0,1,1)
        layoutLeftTop.addWidget(self.LabelDummy, 1,1,1,1)
        layoutLeftTop.addWidget(self.hourJogo, 2,0,1,1)
        layoutLeftTop.addWidget(self.labelLocation, 3,0,1,2)
        layoutLeftTop.addWidget(self.labelCountry, 4,0,1,1)
        layoutLeftTop.addWidget(self.comboCountry, 5,0,1,2)
        layoutLeftTop.addWidget(self.labelCity, 6,0,1,1)
        layoutLeftTop.addWidget(self.comboCity, 7,0,1,2)
        layoutLeftTop.addWidget(self.labelTimezone, 8,0,1,2)
        layoutLeftTop.addWidget(self.editTimezone, 9,0,1,1)
        layoutLeftTop.addWidget(self.LabelCoordenadas, 10,0,1,2)
        layoutLeftTop.addWidget(self.labelLatitude, 11,0,1,1)
        layoutLeftTop.addWidget(self.editLatitude, 12,0,1,1)
        layoutLeftTop.addWidget(self.labelLongitude, 13,0,1,1)
        layoutLeftTop.addWidget(self.editLongitude, 14,0,1,1)
        layoutLeftTop.addWidget(self.labelCalcPlanet, 15,0,1,1)
        layoutLeftTop.addWidget(btCalcula, 16,0,2,2)
        
        layoutLeftBottom.addWidget(self.radioPersonalPlanetsOnly)
        layoutLeftBottom.addWidget(self.radioTranspersonalPlanets)
        
        layoutLeft.addLayout(layoutLeftTop)
        layoutLeft.addLayout(layoutLeftBottom)

        layoutMiddle.addWidget(self.svgIMG)
       
        layoutRightTop.addWidget(self.editResult)
        layoutRightBottom.addWidget(self.editAspectsMinimunOrb)
        
        layoutRight.addLayout(layoutRightTop)
        layoutRight.addLayout(layoutRightBottom)

        mainLayout.addLayout(layoutLeft)
        mainLayout.addLayout(layoutMiddle)
        mainLayout.addLayout(layoutRight)

        widget = QWidget()
        widget.setLayout(mainLayout)
        self.setCentralWidget(widget)

        # Setar dados dos controles
        # date time
        start_date = QDate(1950, 1, 1)
        end_date   = QDate(3000, 12, 31)
        start_time = QTime(0, 0, 0)
        end_time   = QTime(23, 59, 0)

        # setting minimum date time to it
        self.dateJogo.setDateRange(start_date, end_date)
        self.hourJogo.setTimeRange(start_time, end_time)        

        #obter a lista de países
        self.countries = {}
        self.cities_by_country = {}

        self.load_countries()     
        self.comboCountryChanged(self.comboCountry.currentText())
        self.comboCityChanged(self.comboCity.currentText())

        date_UTC = f.return_date_UTC(self.dateJogo.date().toString(Qt.ISODate) +' '+ self.hourJogo.time().toString())
        chart_figure = f.create_astrological_data(2, date_UTC, self.editLatitude.text(), self.editLongitude.text(),
                       self.editTimezone.text(), self.comboCountry.currentData(), self.comboCountry.currentText())  
              
        # The .generate_svg_string() method returns the SVG data as a string
        svg_string = chart_figure.generate_svg_string(remove_css_variables=True) # remove_css_variables for broader compatibility        

        # Load the SVG string into the QSvgWidget
        self.svgIMG.load(QByteArray(svg_string.encode('utf-8')))
       
    def load_countries(self):
        self.comboCountry.blockSignals(True)
        self.comboCountry.clear()

        countries = geolocation.get_countries()

        for iso_code, data in sorted(countries.items(), key=lambda x: x[1]["name"]):
            country_name = data["name"]
            self.comboCountry.addItem(country_name, iso_code)  # userData = ISO

        self.comboCountry.blockSignals(False)

        # Seleciona o primeiro país
        if self.comboCountry.count() > 0:
            self.comboCountry.setCurrentIndex(0)

    def comboCountryChanged(self, text):
        #popular comboBox City
        #encontrar na lista de países aquele com o mesmo índice do 
        
        QApplication.setOverrideCursor(Qt.WaitCursor)
        
        country_code = self.comboCountry.currentData()
             
        if not country_code:
            return

        #encontrar as cidades deste país 
        self.comboCity.blockSignals(True)
        self.comboCity.clear()

        cities = geolocation.get_cities().values()

        self.cities_by_country = {
            city["name"]: city
            for city in cities
            if city["countrycode"] == country_code
        }

        for city_name in sorted(self.cities_by_country.keys()):
            self.comboCity.addItem(city_name)

        if self.comboCity.count() != 0:
            self.comboCity.setCurrentIndex(0)            

        self.comboCity.blockSignals(False)
        QApplication.restoreOverrideCursor()
           
    def comboCityChanged(self, index):
        #achar o fuso horário, latitude e longitude
        QApplication.setOverrideCursor(Qt.WaitCursor)
        
        # getting Latitude and Longitude 
        if not(self.comboCity.currentText() == ''):
            city_name = self.comboCity.currentText()
        
        city = self.cities_by_country.get(city_name)

        if not city:
            return

        self.editTimezone.setText(city["timezone"])
        self.editLatitude.setText(str(round(city["latitude"],4)))
        self.editLongitude.setText(str(round(city["longitude"],4)))
            
        QApplication.restoreOverrideCursor()
    
    def onClickedRadio(self):
        radioButton = self.sender()
        self.labelCalcPlanet.setText(radioButton.planet)

    def btClickButton(self):
        calc_type_planet = self.labelCalcPlanet.text()

        date_UTC = f.return_date_UTC(self.dateJogo.date().toString(Qt.ISODate) +' '+ self.hourJogo.time().toString())
        ceuGol, chart_data, chart_figure = f.create_astrological_data(1, date_UTC, self.editLatitude.text(), self.editLongitude.text(),
                                           self.editTimezone.text(), self.comboCity.currentText(), self.comboCountry.currentText())  
               
        # The .generate_svg_string() method returns the SVG data as a string
        svg_string = chart_figure.generate_svg_string(remove_css_variables=True) # remove_css_variables for broader compatibility        

        # Load the SVG string into the QSvgWidget
        self.svgIMG.load(QByteArray(svg_string.encode('utf-8')))

        #guardar os planetas e os respectivos graus
        list_planets = []       
        list_planets.extend(f.orderedPlanets(ceuGol))

        # criar uma função para ficar somente com os aspectos de orbe menor que 1 grau
        # olhar a variável "orbit", encontrar as que possuem valor absoluto menor que 1
        # depois verificar se são aspectos com planetas válidos (não entra quiron, NN, etc)
        aspect_less_1degree = f.find_aspect_less_1degree(chart_data.aspects, list_planets)

        # somente casas de nascimento diruno
        list_day_house = ["Seventh_House", "Eighth_House", "Ninth_House", "Tenth_House", "Eleventh_House", "Twelfth_House"]
        list_signs = m.Signs.SIGN
        
        #gera o grau da fortuna
        fortune = m.AstrologicalSubjects()
        if (ceuGol.sun.house in list_day_house):            
            fortune_degree = (ceuGol.first_house.abs_pos + ceuGol.moon.abs_pos) - ceuGol.sun.abs_pos
        else:
            fortune_degree = (ceuGol.first_house.abs_pos + ceuGol.sun.abs_pos) - ceuGol.moon.abs_pos

        fortune.abs_pos, fortune.degree, fortune.minute, fortune.second, fortune.sign = f.convert_DecimalDegree_to_MinSec(fortune_degree, 1)

        for count in list_signs:
            if (count['nome'] == fortune.sign):
                fortune.sign_num = count['indice']-1
                break

        #verificar os aspectos para Fortuna, ASC e MC para cada planeta
        #guardar os aspectos e os respectivos graus
        list_aspects = []       
        list_aspects.extend(f.findAspects(fortune.abs_pos, list_planets, ''))
        fortune.aspects = list_aspects
           
        ascendente = m.AstrologicalSubjects()
        ascendente = m.AstrologicalSubjects()
        ascendente.abs_pos, ascendente.degree, ascendente.minute, ascendente.second, ascendente.sign = f.convert_DecimalDegree_to_MinSec(ceuGol.first_house.abs_pos,1)
        list_aspects = []       
        list_aspects.extend(f.findAspects(ascendente.abs_pos, list_planets, ''))
        ascendente.aspects = list_aspects

        meioceu = m.AstrologicalSubjects()
        meioceu.abs_pos, meioceu.degree, meioceu.minute, meioceu.second, meioceu.sign = f.convert_DecimalDegree_to_MinSec(ceuGol.tenth_house.abs_pos,1)
        list_aspects = []       
        list_aspects.extend(f.findAspects(meioceu.abs_pos, list_planets, ''))
        meioceu.aspects = list_aspects

        lua = m.AstrologicalSubjects()
        lua.abs_pos, lua.degree, lua.minute, lua.second, lua.sign = f.convert_DecimalDegree_to_MinSec(ceuGol.moon.abs_pos,1)
        list_aspects = []       
        list_aspects.extend(f.findAspects(lua.abs_pos, list_planets, 'moon'))
        lua.aspects = list_aspects

        fifth_house = m.AstrologicalSubjects()
        fifth_house.abs_pos, fifth_house.degree, fifth_house.minute, fifth_house.second, fifth_house.sign = f.convert_DecimalDegree_to_MinSec(ceuGol.fifth_house.abs_pos,1)
        list_aspects = []       
        list_aspects.extend(f.findAspects(fifth_house.abs_pos, list_planets, ''))
        fifth_house.aspects = list_aspects

        #guardar dados dos ângulos
        angleASC = m.AstrologicalAngles('ASC', ceuGol.first_house.sign_num, f.roundDegrees(ceuGol.first_house.abs_pos))
        angleDSC = m.AstrologicalAngles('DSC', ceuGol.seventh_house.sign_num, f.roundDegrees(ceuGol.seventh_house.abs_pos))
        angleMC  = m.AstrologicalAngles('MC', ceuGol.tenth_house.sign_num, f.roundDegrees(ceuGol.tenth_house.abs_pos))        
        angleFC  = m.AstrologicalAngles('FC', ceuGol.fourth_house.sign_num, f.roundDegrees(ceuGol.fourth_house.abs_pos))        
        angle5th = m.AstrologicalAngles('5ª CASA', ceuGol.fifth_house.sign_num, f.roundDegrees(ceuGol.fifth_house.abs_pos))        
        angleFortune = m.AstrologicalAngles('FORTUNA', fortune.sign_num, f.roundDegrees(fortune.abs_pos))        
        angleMoon = m.AstrologicalAngles('LUA', ceuGol.moon.sign_num, f.roundDegrees(ceuGol.moon.abs_pos))        
        angle11th = m.AstrologicalAngles('11ª CASA', ceuGol.eleventh_house.sign_num, f.roundDegrees(ceuGol.eleventh_house.abs_pos))        
                
        #fazer a verificação das somatórias
        #pontos_mandante, pontos_visitante, pontos_mandante_v2, pontos_visitante_v2 = f.analizePoints(fortune, ascendente, meioceu, lua, fifth_house, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th, calc_type_planet)
        aspects_result = f.analizePoints(fortune, ascendente, meioceu, lua, fifth_house, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th, calc_type_planet)
              
        #escrever o resultado na tela
        self.editResult.clear()
        self.editResult.insertPlainText('************************************      RESULTADO      ************************************\n')
        for count in range(len(aspects_result)):
            self.editResult.insertPlainText(aspects_result[count]+'\n')
        self.editResult.insertPlainText('   \n')
        self.editResult.insertPlainText('   \n')

        self.editResult.insertPlainText('**************************   ASPECTOS DOS ELEMENTOS    **************************\n')        
        self.editResult.insertPlainText('FORTUNA: '+str(fortune.degree) +'º '+ str(fortune.minute) +'\' '+ str(fortune.second) +'" '+ fortune.sign +'\n')
        self.editResult.insertPlainText(' \n')

        #cria lista com os objetos para otimizar as linhas de código de exibição na tela
        list_result = [fortune.aspects_result, ascendente.aspects_result, meioceu.aspects_result, lua.aspects_result, fifth_house.aspects_result]

        for count in range(len(list_result)):
            for ind in range(len(list_result[count])):
                self.editResult.insertPlainText(list_result[count][ind]+'\n')
            
            self.editResult.insertPlainText('   \n')
        self.editResult.insertPlainText('   \n')

        #if (pontos_mandante > pontos_visitante):
        #    sPlacar = ' - MANDANTE GANHA'
        #elif (pontos_mandante < pontos_visitante):
        #    sPlacar = ' - VISITANTE GANHA'
        #else:
        #    sPlacar = ' - EMPATE'
               
        #self.editResult.insertPlainText('*** RESULTADO ASC, MC, FORTUNA, CASA 5 e LUA ***\n')
        #self.editResult.insertPlainText('TOTAL: '+ str(pontos_mandante) +'M x '+ str(pontos_visitante) +'V ' + sPlacar)
        #self.editResult.insertPlainText('        \n')
        #self.editResult.insertPlainText('        \n')


        #if (pontos_mandante_v2 > pontos_visitante_v2):
        #    sPlacar = ' - MANDANTE GANHA'
        #elif (pontos_mandante_v2 < pontos_visitante_v2):
        #    sPlacar = ' - VISITANTE GANHA'
        #else:
        #    sPlacar = ' - EMPATE'

        #self.editResult.insertPlainText('*** RESULTADO MC, FORTUNA, e CASA 5 ***\n')
        #self.editResult.insertPlainText('TOTAL: '+ str(pontos_mandante_v2) +'M x '+ str(pontos_visitante_v2) +'V ' + sPlacar)
        #self.editResult.insertPlainText('        \n')
        #self.editResult.insertPlainText('        \n')

        # CAIXA DE TEXTO DE TERMO, DECANATO E REGENTE
        #colocar os termos, decanato e regente de ASC, MC e 5ª Casa
        self.editResult.insertPlainText('***********************     TERMO, DECANATO E REGENTE     ***********************\n')

        #cria lista com os objetos para otimizar as linhas de código de exibição na tela
        list_result = [angleMC, angleASC, angleFC, angleDSC, angle5th, angle11th, angleFortune, angleMoon]

        for count in range(len(list_result)):
            self.editResult.insertPlainText(list_result[count].name +' '+ f.convert_DecimalDegree_to_MinSec(list_result[count].abs_pos,3)
                                            +' - '+f.portuguese_name_signs(list_result[count].sign) +'\n')
            self.editResult.insertPlainText('TERMO: '+ f.portuguese_name_planets(list_result[count].egypt_term) 
                                            +' DECANATO: '+ f.portuguese_name_planets(list_result[count].decan) 
                                            +' REGENTE: '+ f.portuguese_name_planets(list_result[count].tradicional_regency) +'\n')

            if (count < (len(list_result)-1)):
                self.editResult.insertPlainText('        \n')

        self.editResult.setReadOnly(True)

        # CAIXA DE TEXTO DE ASPECTOS COM ORBE MENOR QUE UM GRAU
        self.editAspectsMinimunOrb.clear()
        self.editAspectsMinimunOrb.insertPlainText('***********  ASPECTOS COM ORBE  MENOR QUE 1º ***********\n')

        for ind in range(len(aspect_less_1degree)):
            self.editAspectsMinimunOrb.insertPlainText(f.portuguese_name_planets(aspect_less_1degree[ind].planet1) +' '+ f.extend_name_aspects(aspect_less_1degree[ind].aspect) +' '+ 
                                             f.portuguese_name_planets(aspect_less_1degree[ind].planet2) +' - orbe: '+ f.convert_DecimalDegree_to_MinSec(aspect_less_1degree[ind].orbit,3) 
                                             +' '+ aspect_less_1degree[ind].type +'\n')
        self.editAspectsMinimunOrb.setReadOnly(True)

app = QApplication(sys.argv)

# Create a Qt widget, which will be our window.
window = MainWindow()
window.setGeometry(0, 0, 1700, 800)
window.show() # IMPORTANT!!!!! Windows are hidden by default.

# centralizar
center = QScreen.availableGeometry(QApplication.primaryScreen()).center()
geo = window.frameGeometry()
geo.moveCenter(center)
window.move(geo.topLeft())


# Start the event loop.
app.exec()