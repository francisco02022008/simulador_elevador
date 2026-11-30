import random
import time
import pygame
from pathlib import Path

andar_atual = random.randint(-2, 8)
contador = 0
while True:
    print(f'andar atual: {andar_atual}')
    andar_escolhido = int(input('andar escolhido [-2 -1 0 1 2 3 4 5 6 7 8]:'))
    if andar_escolhido < -2 or andar_escolhido > 8:
         print('Andar não existe') 
    elif andar_escolhido == '':
          break
    elif andar_atual == andar_escolhido:
                print('O elevador já está no seu andar...')
    else:
        if contador < 1:
            pygame.mixer.init()
            pygame.mixer.music.load(Path(__file__).parent / "musica_elevador.mp3")
            pygame.mixer.music.play(-1)
            contador += 1
        else:
             pygame.mixer.music.unpause()
        while andar_atual != andar_escolhido: 
            time.sleep(1)
            if andar_atual > andar_escolhido:
                print(f'{andar_atual}...', end='\r')
                andar_atual -= 1
            else:
                print(f'{andar_atual}...', end='\r')
                andar_atual += 1
        time.sleep(2)
        pygame.mixer.music.pause()
      
    
                    



