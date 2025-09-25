from pico2d import *

TUK_W, TUK_H = 1280, 1024
open_canvas(TUK_W,TUK_H)

boy = load_image('animation_sheet.png')
bg = load_image('TUK_GROUND.png')


x = TUK_W // 2
y = TUK_H // 2
frame = 0
move = True
dirX = 0
dirY = 0
last_move = 0

def handle_events():
    global move, dirX, dirY,x,y,last_move
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            move = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_LEFT:
                dirX -= 1
                last_move = 2
            elif event.key == SDLK_RIGHT:
                dirX += 1
                last_move = 1
            elif event.key == SDLK_UP:
                dirY += 1
            elif event.key == SDLK_DOWN:
                dirY -= 1
            elif event.key == SDLK_ESCAPE:
                move = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_LEFT:
                dirX = 0
            elif event.key == SDLK_RIGHT:
                dirX = 0
            elif event.key == SDLK_UP:
                dirY = 0
            elif event.key == SDLK_DOWN:
                dirY = 0

    if x < 35:
        x = 35
    if x > TUK_W - 35:
        x = TUK_W - 35
    if y < 45:
        y = 45
    if y > TUK_H - 45:
        y = TUK_H - 45

def main():
    global frame,x,y
    while move:
        clear_canvas()
        bg.draw(TUK_W // 2, TUK_H // 2)
        if dirX == 1:
            boy.clip_draw(frame*100,100,100,100,x,y)
        elif dirX == -1:
            boy.clip_draw(frame*100,0,100,100,x,y)
        else:
            if(last_move == 1):
                boy.clip_draw(frame*100,300,100,100,x,y)
            elif(last_move == 2):
                boy.clip_draw(frame*100,200,100,100,x,y)
            elif(last_move == 0):
                boy.clip_draw(frame*100,300,100,100,x,y)

        update_canvas()
        handle_events()
        frame = (frame + 1) % 8
        x += dirX * 10
        y += dirY * 10
        delay(0.05)

main()

close_canvas()
