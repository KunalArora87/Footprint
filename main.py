import pygame, sys
pygame.init()
W,H=900,650
screen=pygame.display.set_mode((W,H)); pygame.display.set_caption("Tent Footprint Fit Board")
clock=pygame.time.Clock(); font=pygame.font.SysFont("arial",20); small=pygame.font.SysFont("arial",15)
GRID=pygame.Rect(70,130,560,420); CELL=40
tents=[("Solo tent",2,2,(92,156,105)),("Dome tent",3,2,(91,143,190)),("Family tent",3,3,(196,143,83))]
selected=0; placed=[]; alert="Choose a tent, then click an empty grid position."; alert_color=(50,65,75)
def rect_for(cx,cy,w,h): return pygame.Rect(GRID.x+cx*CELL,GRID.y+cy*CELL,w*CELL,h*CELL)
def draw_tent(r,color):
    pygame.draw.rect(screen,color,r,border_radius=7); pygame.draw.rect(screen,(35,55,45),r,2,border_radius=7)
    pygame.draw.line(screen,(245,245,230),(r.left+8,r.bottom-8),(r.centerx,r.top+8),2)
    pygame.draw.line(screen,(245,245,230),(r.right-8,r.bottom-8),(r.centerx,r.top+8),2)
    pygame.draw.polygon(screen,(235,225,190),[(r.centerx-9,r.bottom-3),(r.centerx,r.centery),(r.centerx+9,r.bottom-3)])
running=True
while running:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
        elif e.type==pygame.KEYDOWN:
            if e.key==pygame.K_BACKSPACE and placed: placed.pop(); alert="Last tent removed."; alert_color=(50,65,75)
            elif e.key==pygame.K_r: placed.clear(); alert="Campsite cleared."; alert_color=(50,65,75)
        elif e.type==pygame.MOUSEBUTTONDOWN and e.button==1:
            for i,t in enumerate(tents):
                if pygame.Rect(680,145+i*82,185,62).collidepoint(e.pos): selected=i; break
            else:
                if GRID.collidepoint(e.pos):
                    cx=(e.pos[0]-GRID.x)//CELL; cy=(e.pos[1]-GRID.y)//CELL
                    name,w,h,color=tents[selected]; r=rect_for(cx,cy,w,h)
                    if r.right>GRID.right or r.bottom>GRID.bottom:
                        alert="OUT OF BOUNDS: tent does not fit."; alert_color=(180,55,45)
                    elif any(r.colliderect(p["rect"]) for p in placed):
                        alert="OVERLAP ALERT: choose an empty area."; alert_color=(180,55,45)
                    else: placed.append({"rect":r,"color":color}); alert=f"{name} placed successfully."; alert_color=(40,120,70)
    screen.fill((242,246,239))
    screen.blit(font.render("Tent Footprint Fit Board",True,(35,55,42)),(70,45))
    screen.blit(small.render("Select a tent shape and place it inside the campsite. No overlap is allowed.",True,(65,80,68)),(70,78))
    pygame.draw.rect(screen,(220,232,211),GRID)
    for x in range(GRID.left,GRID.right+1,CELL): pygame.draw.line(screen,(170,190,165),(x,GRID.top),(x,GRID.bottom))
    for y in range(GRID.top,GRID.bottom+1,CELL): pygame.draw.line(screen,(170,190,165),(GRID.left,y),(GRID.right,y))
    pygame.draw.rect(screen,(75,105,70),GRID,3)
    for p in placed: draw_tent(p["rect"],p["color"])
    screen.blit(font.render("Tent shapes",True,(35,55,42)),(680,105))
    for i,(name,w,h,color) in enumerate(tents):
        r=pygame.Rect(680,145+i*82,185,62); pygame.draw.rect(screen,(218,232,245) if i==selected else (255,255,255),r,border_radius=8)
        pygame.draw.rect(screen,(65,95,120),r,2 if i==selected else 1,border_radius=8)
        screen.blit(small.render(name,True,(35,45,55)),(r.x+10,r.y+9)); screen.blit(small.render(f"Footprint: {w} x {h} cells",True,(65,75,85)),(r.x+10,r.y+32))
    screen.blit(font.render(f"Tents placed: {len(placed)}",True,(35,55,42)),(680,420))
    for i in range(0,len(alert),27): screen.blit(small.render(alert[i:i+27],True,alert_color),(680,455+(i//27)*21))
    screen.blit(small.render("Backspace: remove last   R: clear",True,(65,75,85)),(680,555))
    pygame.display.flip(); clock.tick(60)
pygame.quit(); sys.exit()
