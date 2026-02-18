import pygame
import sys
pygame.init()
score=0
sorm=str(score)
screen=pygame.display.set_mode(size=(1700,1000))
pygame.display.set_caption('match')
font=pygame.font.SysFont('Comic sans',50)
sctw=pygame.image.load('PyGame/Match Game/school.jpg')
sc = pygame.transform.scale(sctw, (100, 100))
sch=pygame.Rect(100,200,100,100)
stfds=pygame.image.load('PyGame/Match Game/stop.png')
st = pygame.transform.scale(stfds, (100, 100))
sth=pygame.Rect(100,100,100,100)
wsfe=pygame.image.load('PyGame/Match Game/warn.jpg')
w= pygame.transform.scale(wsfe, (100, 100))
wh=pygame.Rect(100,300,100,100)
black=pygame.Rect(500,500,100,100)

scr=font.render('school zone',True,'white')
scrh=pygame.Rect(300,100,100,100)
strr=font.render('stop',True,'white')
strh=pygame.Rect(300,300,100,100)
wr=font.render('caution',True,'white')
wrh=pygame.Rect(300,200,100,100)
scored=font.render(sorm, True, 'white')
images={'school':{'name':sch,'click': False},'stop':{'name':sth,'click': False},'warn':{'name':wh,'click': False}}
text={'school':{'name':scrh,'click': False,'answer':sch},'stop':{'name':strh,'click': False,'answer':sth},'warn':{'name':wrh,'click': False,'answer':wh}}

def draw():
    screen.blit(st,(100,100))
    screen.blit(sc,(100,200))
    screen.blit(w,(100,300))
    screen.blit(wr,(300,100))
    screen.blit(strr,(300,300))
    screen.blit(scr,(300,200))
    screen.blit(scored,(500,500))


clickimage=False

while True:
    scored=font.render(sorm,True,'white')
    draw()

    pygame.display.update()
    for event in pygame.event.get():
        if event.type==pygame.MOUSEBUTTONDOWN:
            if clickimage==False:
                for game in images:
                    if images[game]['name'].collidepoint(pygame.mouse.get_pos()) and images[game]['click']==False:
                        print('YES')
                        s=pygame.mouse.get_pos()
                        pygame.draw.circle(screen, 'white', s, 10)
                        print(game)
                        clickimage=game
                        images[game]['click']=True
            else:
                for name in text:
                    if text[name]['name'].collidepoint(pygame.mouse.get_pos()) and text[name]['click']==False:
                        d=pygame.mouse.get_pos()
                        pygame.draw.circle(screen, 'white', d, 10)
                        pygame.draw.line(screen, 'white',s,d,10 )
                        if images[clickimage]['name'] == text[name]['answer']:
                     
                            score+=10
                            sorm=str(score)
                            pygame.draw.rect(screen, 'black', black)
                        print(name)
                        clickimage=False
                        text[name]['click']=True
                    
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()