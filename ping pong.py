import turtle
#setup window================================================
window=turtle.Screen()
window.title("Pin Pong Game By Rawan")
window.setup(width=800 , height=600)
window.tracer(0)#set dalay for update drwings
window.bgcolor(.1,.1,.1)#3 value red green blue 0 for 1
#setup game objects ====================
#ball
ball=turtle.Turtle()
ball.speed(0) #darwing speed (fastest)
ball.shape("circle")
ball.color("lime")
#scale factor * default size (20px *20px)
ball.shapesize(stretch_len=1,stretch_wid=1)
ball.goto(x=0,y=0) # start position
ball.penup()# stop drawing lines when moving 
ball_dx,ball_dy=1,1
ball_speed=.3

# center line 
center_line=turtle.Turtle()
center_line.speed(0)
center_line.shape("square")
center_line.color("white")
#width =>500px =25*20px
center_line.shapesize(stretch_len=.1,stretch_wid=25)
center_line.penup()
center_line.goto(0,0)

#player1
player1=turtle.Turtle()
player1.speed(0)
player1.shape("square")
player1.shapesize(stretch_len=1,stretch_wid=5)
player1.color("cyan")
player1.penup()
player1.goto(x=-350,y=0)

#player2
player2=turtle.Turtle()
player2.speed(0)
player2.shape("square")
player2.shapesize(stretch_len=1,stretch_wid=5)
player2.color("magenta")
player2.penup()
player2.goto(x=350,y=0)

#screen text
score=turtle.Turtle()
score.speed(0)
score.color("white")
score.penup()
score.goto(x=0,y=260)
score.write("player1:0,player2:0",align="center",font=("Courier",14,"normal"))
score.hideturtle()#we hide the object because we only want to see the text
p1_score,p2_score=0,0 #varibale to hold player 1 & 2
# players movement======================
player_speed=20
def p1_move_up():
    player1.sety(player1.ycor()+player_speed)
def p1_move_down():
    player1.sety(player1.ycor()-player_speed)   

def p2_move_up():
    player2.sety(player2.ycor()+player_speed)
def p2_move_down():
    player2.sety(player2.ycor()-player_speed) 


#get users input (key bindings)    
window.listen() #tell window to user input
window.onkeypress(p1_move_up,"w")# ensure the keyboard in "en" and "small"
window.onkeypress(p1_move_down,"s")
window.onkeypress(p2_move_up,"Up")
window.onkeypress(p2_move_down,"Down")

#game loop==============================
while True:
    window.update()

    #ball movement
    ball.setx(ball.xcor() +(ball_dx* ball_speed))
    ball.sety(ball.ycor()+(ball_dy*ball_speed))

    #ball & boarders collisions
    if(ball.ycor()>290): #290=>300(top boarder)-10(half ball size)
        ball.sety(290)
        ball_dy *=-1 #invert y direction
    if(ball.ycor()<-290): #290=>300(top boarder)-10(half ball size)
        ball.sety(-290)
        ball_dy *=-1 #invert y direction
    #ball & players collisions=============================
    #collision with player 1

    if ball.xcor()<-340 and ball.xcor() > -350 and ball.ycor() > (player1.ycor()-60) and ball.ycor() < (player1.ycor()+60) :
        ball.setx(-340) 
        ball_dx *=-1 

    if ball.xcor()>340 and ball.xcor()<350 and ball.ycor()>(player2.ycor()-60) and ball.ycor()<(player2.ycor()+60) :
        ball.setx(340) 
        ball_dx *=-1



    #score handling
    if(ball.xcor()>390):
        ball.goto(0,0)
        ball_dx *=-1#invert x direction
        score.clear()
        p1_score +=1
        score.write(f"player1:{p1_score},player2:{p2_score}",align="center",font=("Courier",14,"normal"))


    if(ball.xcor()< -390):
        ball.goto(0,0)
        ball_dx *=-1#invert x direction
        score.clear()
        p2_score +=1
        score.write(f"player1:{p1_score},player2:{p2_score}",align="center",font=("Courier",14,"normal"))

        