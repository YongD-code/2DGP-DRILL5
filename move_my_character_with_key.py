from pico2d import *

TUK_W, TUK_H = 1280, 1024
open_canvas(TUK_W,TUK_H)

boy = load_image('animation_sheet.png')
bg = load_image('TUK_GROUND.png')


x = TUK_W // 2
y = TUK_H // 2
frame = 0
move = True

def handle_events():
    global move
    global x,y
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            move = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_LEFT:
                x -= 10
            elif event.key == SDLK_RIGHT:
                x += 10
            elif event.key == SDLK_UP:
                y += 10
            elif event.key == SDLK_DOWN:
                y -= 10
            elif event.key == SDLK_ESCAPE:
                move = False
    pass



def main():
    global frame
    while move:
        clear_canvas()
        bg.draw(TUK_W // 2, TUK_H // 2)
        boy.clip_draw(frame*100,100*1,100,100,x,y)
        update_canvas()
        handle_events()
        frame = (frame + 1) % 8
        delay(0.05)
    pass


main()

close_canvas()
