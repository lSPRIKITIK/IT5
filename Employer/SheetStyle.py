
class stylesheet:
    fire_button = """
                   QPushButton {
                       font-size: 10pt; 
                       font-family: 'Arial'; 
                       font-weight: 'bold';
                       background-color: #800000;
                       color: white;
                       border: 1px solid #7b6772;
                       border-radius: 15px; 
                       padding: 5px; 
                   }
                   QPushButton:pressed {
                       background-color: #0a0500;
                   }
               """
    add_button = """
            QPushButton {
                font-size: 10pt; 
                font-family: 'Arial'; 
                font-weight: 'bold';
                background-color: #54b453;
                color: white;
                border: 1px solid #abb5bf;
                border-radius: 15px; 
                padding: 5px; 
            }
            QPushButton:pressed {
                background-color: #0a0500;
            }
        """
    search_button = """
        QPushButton {
            background-color: #dfe9f3; 
            border: 1px solid
         }
        QPushButton:pressed {
            background-color: #0a0500;
        }
         """
    table = """
            QTableWidget {
                background-color: #F0F0F0;
                border: 3px solid #eeeeee;
                gridline-color: #888888;
                color: black; 
            }
            QTableWidget::item {
            }"""
    refresh = """
    QPushButton {
                font-size: 10pt; 
                font-family: 'Arial'; 
                font-weight: 'bold';
                background-color: #fcc241;
                color: black;
                border: 1px solid #abb5bf;
                border-radius: 15px; 
                padding: 5px; 
            }
            QPushButton:pressed {
                background-color: #0a0500;
            }
    """
    input_background = """
            QWidget {
                background-color: white ;
                border-radius: 20px; 
            }
        """
    emp_background = """
    QWidget {
      background-color: #2f363e;
       border-radius: 10px; 
    }
    """
    hourly_rate = """
    QPushButton {
                font-size: 10pt; 
                font-family: 'Arial'; 
                font-weight: 'bold';
                background-color: #f0f0f0;
                color: black;
                border: 1px solid #abb5bf;
                border-radius: 15px; 
                padding: 5px; 
            }
            QPushButton:pressed {
                background-color: #0a0500;
            }
    """
    pages_background = """
    QWidget {
            background-color: #2f363e; 
            border-radius: 10px
        }
    """
    not_on_page = """
    QPushButton {
                font-size: 10pt; 
                font-family: 'Arial'; 
                font-weight: 'bold';
                background-color: #01adea;
                color: black;
                border-radius: 15px; 
                padding: 5px; 
            }
    QPushButton:pressed {
        background-color: #0a0500;
    }
    """
    on_page = """
    QPushButton {
                font-size: 10pt; 
                font-family: 'Arial'; 
                font-weight: 'bold';
                background-color: #dadada;
                color: black;
                border-radius: 15px; 
                padding: 5px; 
            }
    """
    rates = """
Associate         ->   ₱200
Technician       ->   ₱150
Analyst             ->   ₱300
I.T Specialist    ->   ₱450
Manager          ->   ₱500
Director            ->   ₱850
        """
