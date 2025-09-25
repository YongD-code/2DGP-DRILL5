from pico2d import *

TUK_W, TUK_H = 1280, 1024
open_canvas(TUK_W,TUK_H)

boy = load_image('animation_sheet.png')
bg = load_image('TUK_GROUND.png')


x = TUK_W // 2
y = TUK_H // 2

def handle_events():
    pass



def main():

    while True:
        clear_canvas()
        bg.draw(TUK_W // 2, TUK_H // 2)
        boy.draw(x,y)
        update_canvas()
        handle_events()
        delay(0.05)
    pass


main()

close_canvas()
