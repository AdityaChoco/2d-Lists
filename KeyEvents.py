import pgzrun, random, pyautogui, time
WIDTH,HEIGHT=pyautogui.size()
HEIGHT=HEIGHT-100
TITLE="Tom & Jerry"
jerry1="jerry.png"
jerry2="jerry2.png"
jerryimg=jerry1
Jerry=Actor(jerryimg)
Jerry.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
dog=Actor("dog.png")
dog.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)

gameover=False
score=0
Tom=Actor("tom.jpeg")
Tom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)

def draw():
    if gameover==False:
        screen.blit("bgforest.png",(0,0))
        Tom.draw()
        Jerry.draw()
        dog.draw()        
        screen.draw.text(f"score={score}",(50,50))
    else:
        screen.clear()

        m=""
        screen.draw.text("Game Over",center=(WIDTH/2,HEIGHT/2),fontsize=120)
        if score<50:
            m="Better luck next time :("
        elif score<100:
            m="Great job!"
        else:
            m="WOW! YOUR'E AMAZING! :)"
        screen.draw.text(m,(WIDTH/2,HEIGHT/3),fontsize=50)

def update():
    global score,jerryimg

    if jerryimg==jerry1:
        jerryimg=jerry2
    elif jerryimg==jerry2:
        jerryimg=jerry1
    Jerry.image=jerryimg
    if keyboard.up:
        if Tom.y>0:
            Tom.y-=10
    if keyboard.down:
        if Tom.y<HEIGHT-50:
            Tom.y+=10
    if keyboard.right:
        if Tom.x<WIDTH-50:
         Tom.x+=10
    if keyboard.left:
        if Tom.x>0:
          Tom.x-=10
    
    if Tom.colliderect(Jerry):
        Tom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
        print("Good Job!!!")
        score+=10

    if Tom.colliderect(dog):
        Tom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
        print("Uh Oh")
        score-=10
    
    if random.randint(1,50)<6:
        r=random.randint(1,4)
        if r==1:
            jerryup()
        elif r==2:
            jerrydown()
        elif r==3:
            jerryleft()
        elif r==4:
            jerryright()


    if random.randint(1,50)<6:
        r=random.randint(1,4)
        if r==1:
            dogup()
        elif r==2:
            dogdown()
        elif r==3:
            dogleft()
        elif r==4:
            dogright()

# def on_key_down(key):
#     print(key)
#     if key==keys.RIGHT:
#         Tom.x+=10
        
# def move_jerry():
    # Jerry.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
    # Jerry.pos=Jerry.x+(random.randint(-10,10)),Jerry.y+(random.randint(-10,10))

def jerryup():
    if Jerry.y>0:
        Jerry.y-=50

def jerrydown():
    if Jerry.y<HEIGHT-50:
        Jerry.y+=50

def jerryleft():
    if Jerry.x>0:
     Jerry.x-=50

def jerryright():
    if Jerry.x<WIDTH-50:
      Jerry.x+=50

def dogup():
    dog.y-=50

def dogdown():
    dog.y+=50

def dogleft():
    dog.x-=50

def dogright():
    dog.x+=50


def over():
    global gameover
    gameover=True



# clock.schedule_interval(move_jerry)
clock.schedule(over,30.0)
pgzrun.go()