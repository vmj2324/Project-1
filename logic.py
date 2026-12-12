import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget
from gui import *
import csv

class Logic(QWidget, Ui_Form):
    def __init__(self):

        super().__init__()

        self.setupUi(self)


        self.pushButton.clicked.connect(lambda: self.process_vote())
        self.Jane_radiobutton.hide()
        self.John_radiobutton.hide()

        self.__filename = "Data.csv"

    def process_vote(self) -> None:
        """
        Validate voter IDs, prevent duplicate votes, and record votes.
        """



        try:
            id_string = self.Id_textbox.text().lower().strip()



            if not id_string:
                raise ValueError

            jane = self.Jane_radiobutton.isChecked()
            john = self.John_radiobutton.isChecked()

            id_int = int(id_string)

            if len(id_string) != 5 or not id_string.isdigit():
                raise ValueError

            try:

                with open(self.__filename, 'r', newline='') as file:
                    reader = csv.reader(file)

                    for row in reader:
                        if row and row[0] == id_string:
                            self.message.setStyleSheet("color: green;")
                            self.message.setText("You have already voted")
                            return

            except FileNotFoundError:
                pass



            if id_int <= 0:
                raise ValueError

            self.Jane_radiobutton.show()
            self.John_radiobutton.show()

            if self.John_radiobutton.isChecked():
                voted_for ="John"
                self.Jane_radiobutton.hide()
                self.John_radiobutton.hide()


            elif self.Jane_radiobutton.isChecked():
                voted_for = "Jane"
                self.Jane_radiobutton.hide()
                self.John_radiobutton.hide()

            else:

                return



            data = [id_string, voted_for]

            self.message.setStyleSheet("color: white;")
            self.message.setText(f"You voted for {voted_for} ")

            with open(self.__filename, 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(data)

                if not id_string:
                    raise ValueError
                self.Id_textbox.setFocus()



            if jane:
                self.Jane_radiobutton.setAutoExclusive(False)
                self.Jane_radiobutton.setChecked(False)
                self.Jane_radiobutton.setAutoExclusive(True)

            if john:
                self.John_radiobutton.setAutoExclusive(False)
                self.John_radiobutton.setChecked(False)
                self.John_radiobutton.setAutoExclusive(True)

            self.Id_textbox.clear()
            self.Id_textbox.setFocus()





        except ValueError:
            self.message.setStyleSheet("color: red;")
            self.message.setText("Enter a positive 5 digit Number ID")
            self.Id_textbox.clear()
            self.Id_textbox.setFocus()

















        #pass



