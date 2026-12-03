define config.console = True

define r = "Rimi"
define a = "Amma"
define d = "Dadi"

default story_yay = False
default storyy_yay = False
default quiz_score = 0

image bga = im.Scale("images/renpybg.webp", 1980, 1080)
image bgb = im.Scale("images/bgb.jpg", 1980, 1080)
image bgc = im.Scale("images/bgc.jpg", 1980, 1080)

image r = "images/rimi.png"
image a = "images/amma.png"
image d = "images/dadi.png"

transform rimi_position:
    xalign 0.5
    yalign 0.7
    zoom 0.3

transform amma_position:
    xalign 0.1
    yalign 0.7
    zoom 0.5

transform dadi_position:
    xalign 0.9
    yalign 0.7
    zoom 0.4

label start:
    scene bga with fade
    play music "audio/bgmusic.mp3" fadein 1.0
    show r at rimi_position with dissolve
    r "Amma tell me about some horror tales."
    show a at amma_position with dissolve
    a "Rimi what if you get scared?"
    show d at dadi_position with dissolve
    d "What is going on rimi and rimi's amma?"
    show r at rimi_position with dissolve
    r "Dadi Dadi!! I'm glad you are here. Amma is saying I'll be scared of horror                  stories."
    show a at amma_position with dissolve
    a "See! How stubborn she is."
    scene bgb with fade
    show d at dadi_position with dissolve
    d "It's okay. Let her be scared then." 

define config.console = True

define e = "Rimii"
define a = "Amma"
define d = "Dadi"

image bgb = im.Scale("images/bgb.jpg", 1980, 1080)

image e = "images/rimiii.png"
image a = "images/amma.png"
image d = "images/dadi.png"

transform rimii_position:
    xalign 0.5
    yalign 0.7
    zoom 0.3

transform amma_position:
    xalign 0.1
    yalign 0.7
    zoom 0.5

transform dadi_position:
    xalign 0.9
    yalign 0.7
    zoom 0.4

label rimii_scene:
    scene bgb with fade
    show e at rimii_position with dissolve
    e "Umm dadi it's okay."
    show a at amma_position with dissolve
    a "what happened rimi?"
    show d at dadi_position with dissolve
    d "yes Rimi what hapened? weren't you eager to hear horror tales?"
    show a at amma_position with dissolve
    a "Rimi tell me  what stories you wanna listen to"
    show d at dadi_position with dissolve
    d "yes lemme give you options rimi."

label story_choices:
    menu:
        "Achari" if not story_yay:
            $ stor_yay = True
            jump ok_story
        
        "Masan" if not storyy_yay:
            $ storyy_yay = True
            jump ok_storyy

        "No stories":
            jump ending_scene

label ok_story:
    scene bgc with fade
    r "no!"
    jump story_choices

label ok_storyy:
    scene bgc with fade
    r "no!"
    jump story_choices

label ending_scene:
    if story_yay and storyy_yay:
        d "Don't be scared Rimi!"
        r "Okay Dadi! As you say!"

    elif story_yay:
        d "yes!"

    elif storyy_yay:
        r "yes!"

    else:
        r "Let's not dadi I'm really scared!"

    jump mini_quiz

label mini_quiz:
    scene bga with fade
    "QUICK CHECK: What did you learn from this interaction?"

    menu:
        "Rimi is scared of horror tales.":
            $ quiz_score += 1
            "Correct!"
            jump show_results

        "Dadi and amma are teasing Rimi":
            $ quiz_score += 1
            "Correct!"
            jump show_results

label show_results:
    "Your final score is[quiz_score] out of 1."

    hide r with dissolve
    hide a with dissolve       
    hide d with dissolve 

return