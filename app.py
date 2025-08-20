import os #Lägger till import OS här
import numpy as np #Importerar numpy här
from dotenv import load_dotenv

load_dotenv()
def random_number_generator(): #Lägger till kolon här
    secret = os.getenv('SUPER_SECRET_PHRASE')
    if secret == '1up': #Lägger till dubbelt == här 
        print(np.random.randint(1, 101))
    else:
        print("Access denied: invalid or missing secret phrase.")

if __name__ == "__main__":
    random_number_generator()
