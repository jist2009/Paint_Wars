
from robot import * 
import numpy as np
import random 
nb_robots = 0
debug = True

class Robot_player(Robot):

    team_name = "braintenberg_avoider"
    robot_id = -1
    iteration = 0

    def __init__(self, x_0, y_0, theta_0, name="n/a", team="n/a"):
        global nb_robots
        self.robot_id = nb_robots
        nb_robots+=1
        super().__init__(x_0, y_0, theta_0, name=name, team=team)

    def step(self, sensors, sensor_view=None, sensor_robot=None, sensor_team=None):

        sensor_to_wall = []
        sensor_to_robot = []
        for i in range (0,8):
            if  sensor_view[i] == 1:
                sensor_to_wall.append( sensors[i] )
                sensor_to_robot.append(1.0)
            elif  sensor_view[i] == 2:
                print("je vois un robot")
                sensor_to_wall.append( 1.0 )
                sensor_to_robot.append( sensors[i] )
            else:
                sensor_to_wall.append(1.0)
                sensor_to_robot.append(1.0)

        if debug == True:
            if self.iteration % 100 == 0:
                print ("Robot avoider",self.robot_id," (team "+str(self.team_name)+")","at step",self.iteration,":")
                print ("\tsensors (distance, max is 1.0)  =",sensors)
                print ("\t\tsensors to wall  =",sensor_to_wall)
                print ("\t\tsensors to robot =",sensor_to_robot)
                print ("\ttype (0:empty, 1:wall, 2:robot) =",sensor_view)
                print ("\trobot's avoider (if relevant)      =",sensor_robot)
                print ("\trobot's avoider (if relevant)      =",sensor_team)

        # Donc sensor wall = 
        print("liste robot", sensor_to_robot)
        left = 0.0 
        right = 0.0
        left = (sensor_to_wall[5] + sensor_to_wall[6] + sensor_to_wall[7] + sensor_to_robot[5] + sensor_to_robot[6] + sensor_to_robot[7] ) / 3
        right = (sensor_to_wall[1] + sensor_to_wall[2] + sensor_to_wall[3] +seb) / 3
        print("left vaut ",left, " right vaut ", right)
        front = sensor_to_wall[0]
        
        translation = front 
        rotation = (right - left) + 0.1
        
        # Petite variation aléatoire si l’environnement est parfaitement symétrique
        #if abs(rotation) < 0.01:
        #    rotation += random.uniform(-0.1, 0.1)

        if debug:
            print(f"rotation vaut {rotation:.2f}, translation vaut {translation:.2f}")

        self.iteration = self.iteration + 1        
        return translation, rotation, False


"""

ensors: renvoie la distance à l’obstacle (pas d’obstacle: 1.0)
sensor_view: renvoie le type de l’obstacle touché (0: rien, 1: mur, 2: robot)
sensor_robot: renvoie le numéro du robot touché (si c’est un robot)
sensor_team: renvoie le nom de l’équipe du robot touché (si c’est un robot

    comportement "évite les obstacles (murs et robots)" (fichier robot_braitenberg_avoider.py, à créer - modifiez ensuite le code présent pour utiliser plus de deux senseurs).
    comportement "va vers les murs et ignore les robots", (fichier robot_braitenberg_loveWall.py, à créer)
    comportement "évite les murs et ignore les robots", (fichier robot_braitenberg_hateWall.py, à créer)
    comportement "va vers les robots et ignore les murs" (fichier robot_braitenberg_loveBot.py, à créer)
    comportement "évite les autres robots et ignore les murs" (fichier robot_braitenberg_hateBot.py, à créer).

Remarques:

    pour tester les comportements loveBot et hateBot, vous devez ajouter quelques robots. Pour cela, modifiez la fonction initialize_robots de votre fichier config.
    "ignorer" signifie que l'objet est comme transparent (donc pas pris en compote).
    même si ce n'est pas obligatoire, il est possible de répondre à l'ensemble des questions en utilisant uniquement les senseurs sensor_front, sensor_front_right et sensor_front_left

    
    """
