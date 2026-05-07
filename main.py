@namespace
class SpriteKind:
    Title = SpriteKind.create()
    Thomas = SpriteKind.create()
    Table = SpriteKind.create()
    Judge = SpriteKind.create()
    Prosecution = SpriteKind.create()
    Defendant = SpriteKind.create()
    Objection = SpriteKind.create()
    B = SpriteKind.create()

def on_b_pressed():
    global Objection_Graphic
    if Objection_1 == True:
        music.stop_all_sounds()
        Objection_Graphic = sprites.create(assets.image("""
                Objection
                """),
            SpriteKind.Objection)
        music.play(music.melody_playable(music.small_crash),
            music.PlaybackMode.UNTIL_DONE)
    if Objection_1 == False:
        pass
controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)

def on_on_destroyed(sprite):
    global Marshall, Table2, Lee, Lincoln, Representing, Branch, Objection_Graphic
    scene.set_background_image(assets.image("""
        Judge
        """))
    Marshall = sprites.create(assets.image("""
            John Marshall
            """),
        SpriteKind.Judge)
    Marshall.set_position(85, 78)
    Marshall.change_scale(2.7, ScaleAnchor.MIDDLE)
    Table2 = sprites.create(assets.image("""
        Judge Table
        """), SpriteKind.Table)
    color.start_fade(color.black, color.original_palette, 2000)
    color.pause_until_fade_done()
    game.show_long_text("John Marshall: Good morning, everyone. Be seated. Case number 5-U.S.-137, Marbury v. Madison, is now in session before the Court. I am Judge Marshall presiding. Too bad neither Madison, nor Marbury, could join us today. Can I have the parties please introduce themselves for the record, starting with the plaintiff?",
        DialogLayout.BOTTOM)
    pause(500)
    sprites.destroy(Marshall, effects.none, 100)
    sprites.destroy(Table2, effects.none, 100)
    scene.set_background_image(assets.image("""
        Prosecutor Side
        """))
    Lee = sprites.create(assets.image("""
            Charles Lee
            """),
        SpriteKind.Prosecution)
    Lee.change_scale(2.2, ScaleAnchor.MIDDLE)
    Lee.set_position(88, 78)
    Table2 = sprites.create(assets.image("""
            Prosecutor Table
            """),
        SpriteKind.Table)
    pause(500)
    game.show_long_text("Charles Lee: I am Charles Lee, representing William Marbury",
        DialogLayout.BOTTOM)
    pause(1000)
    sprites.destroy(Lee, effects.none, 100)
    sprites.destroy(Table2, effects.none, 100)
    scene.set_background_image(assets.image("""
        Defense Side
        """))
    Lincoln = sprites.create(assets.image("""
            Levi Lincoln
            """),
        SpriteKind.Defendant)
    Lincoln.change_scale(2.2, ScaleAnchor.MIDDLE)
    Lincoln.set_position(68, 78)
    Table2 = sprites.create(assets.image("""
            Defense Table
            """),
        SpriteKind.Table)
    pause(500)
    game.show_long_text("Levi Lincoln: I am Levi Lincoln, representing...",
        DialogLayout.BOTTOM)
    pause(500)
    sprites.destroy_all_sprites_of_kind(SpriteKind.Defendant)
    Lincoln = sprites.create(assets.image("""
            Levi Lincoln Thinking
            """),
        SpriteKind.Defendant)
    Lincoln.change_scale(2.2, ScaleAnchor.MIDDLE)
    Lincoln.set_position(68, 78)
    Table2 = sprites.create(assets.image("""
            Defense Table
            """),
        SpriteKind.Table)
    pause(1000)
    Representing = game.ask_for_string("Who are you representing? Last name.")
    if Representing == "MADISON":
        pause(500)
        sprites.destroy_all_sprites_of_kind(SpriteKind.Defendant)
        Lincoln = sprites.create(assets.image("""
                Levi Lincoln
                """),
            SpriteKind.Defendant)
        Lincoln.change_scale(2.2, ScaleAnchor.MIDDLE)
        Lincoln.set_position(68, 78)
        Table2 = sprites.create(assets.image("""
                Defense Table
                """),
            SpriteKind.Table)
        game.show_long_text("Levi Lincoln: James Madison", DialogLayout.BOTTOM)
        pause(1000)
        sprites.destroy(Lincoln, effects.none, 100)
        sprites.destroy(Table2, effects.none, 100)
        sprites.destroy_all_sprites_of_kind(SpriteKind.Table)
        scene.set_background_image(assets.image("""
            Judge
            """))
        Marshall = sprites.create(assets.image("""
                John Marshall
                """),
            SpriteKind.Judge)
        Marshall.change_scale(2.7, ScaleAnchor.MIDDLE)
        Marshall.set_position(85, 78)
        Table2 = sprites.create(assets.image("""
            Judge Table
            """), SpriteKind.Table)
        pause(500)
        game.show_long_text("John Marshall: The Court has reviewed the pleadings. We are here today on the plaintiff's motion for writ of mandamus to compel the Secretary of State to deliver his commission as a Justice of the Peace for the District of Columbia. Plaintiff, please present your side of the case.",
            DialogLayout.BOTTOM)
        pause(1000)
        sprites.destroy(Marshall, effects.none, 100)
        sprites.destroy(Table2, effects.none, 100)
        scene.set_background_image(assets.image("""
            Prosecutor Side
            """))
        Lee = sprites.create(assets.image("""
                Charles Lee
                """),
            SpriteKind.Prosecution)
        Lee.change_scale(2.2, ScaleAnchor.MIDDLE)
        Lee.set_position(88, 78)
        Table2 = sprites.create(assets.image("""
                Prosecutor Table
                """),
            SpriteKind.Table)
        pause(500)
        game.show_long_text("Charles Lee: May it please the Court, my client has a legal right to his commission that cannot be ignored by the executive branch. We ask this Court to issue a writ of mandamus to ensure that the laws of this country are followed and that Mr. Marbury receives the office to which he was lawfully appointed.",
            DialogLayout.BOTTOM)
        pause(1000)
        sprites.destroy(Lee, effects.none, 100)
        sprites.destroy(Table2, effects.none, 100)
        scene.set_background_image(assets.image("""
            Judge
            """))
        Marshall = sprites.create(assets.image("""
                John Marshall
                """),
            SpriteKind.Prosecution)
        Marshall.change_scale(2.7, ScaleAnchor.MIDDLE)
        Marshall.set_position(85, 78)
        Table2 = sprites.create(assets.image("""
            Judge Table
            """), SpriteKind.Table)
        pause(500)
        game.show_long_text("John Marshall: The Court will now hear from the government. Mr. Lincoln, you were acting Secretary of State when these commissions were signed. What say you to Mr. Lee's demand? ",
            DialogLayout.BOTTOM)
        pause(1000)
        sprites.destroy(Marshall, effects.none, 100)
        sprites.destroy(Table2, effects.none, 100)
        scene.set_background_image(assets.image("""
            Defense Side
            """))
        Lincoln = sprites.create(assets.image("""
                Levi Lincoln
                """),
            SpriteKind.Defendant)
        Lincoln.change_scale(2.2, ScaleAnchor.MIDDLE)
        Lincoln.set_position(68, 78)
        Table2 = sprites.create(assets.image("""
                Defense Table
                """),
            SpriteKind.Table)
        pause(500)
        game.show_long_text("Levi Lincoln:  Your Honor, the delivery of commissions is an...",
            DialogLayout.BOTTOM)
        Branch = game.ask_for_string("What government branch deliver's commissions?")
        if Branch == "Executive":
            game.show_long_text("Levi Lincoln:  Executive branch action. The President's decisions in this area are political, and the Court has no power to interfere with the executive branch.",
                DialogLayout.BOTTOM)
            sprites.destroy(Lincoln, effects.none, 100)
            sprites.destroy(Table2, effects.none, 100)
            scene.set_background_image(assets.image("""
                Prosecutor Side
                """))
            Lee = sprites.create(assets.image("""
                    Charles Lee Pointing
                    """),
                SpriteKind.Prosecution)
            Lee.change_scale(2.2, ScaleAnchor.MIDDLE)
            Lee.set_position(88, 78)
            Table2 = sprites.create(assets.image("""
                    Prosecutor Table
                    """),
                SpriteKind.Table)
            pause(500)
            game.show_long_text("Charles Lee: Nonsense! A signed commission is a legal document. We call the witness to the stand to prove these documents exist.",
                DialogLayout.BOTTOM)
            pause(1000)
            sprites.destroy(Lee, effects.none, 100)
            sprites.destroy(Table2, effects.none, 100)
            scene.set_background_image(assets.image("""
                Defense Side
                """))
            Lincoln = sprites.create(assets.image("""
                    Levi Lincoln Stumped
                    """),
                SpriteKind.Defendant)
            Lee.change_scale(2.2, ScaleAnchor.MIDDLE)
            Lee.set_position(88, 78)
            Table2 = sprites.create(assets.image("""
                    Prosecutor Table
                    """),
                SpriteKind.Table)
            pause(500)
        else:
            game.show_long_text("Levi Lincoln: " + Branch, DialogLayout.BOTTOM)
            sprites.destroy_all_sprites_of_kind(SpriteKind.Defendant, effects.none, 100)
            music.stop_all_sounds()
            Objection_Graphic = sprites.create(assets.image("""
                    Objection
                    """),
                SpriteKind.Objection)
            music.play(music.melody_playable(music.small_crash),
                music.PlaybackMode.UNTIL_DONE)
            pause(1000)
            sprites.destroy(Objection_Graphic, effects.none, 100)
            Lincoln = sprites.create(assets.image("""
                    Levi Lincoln Shocked
                    """),
                SpriteKind.Defendant)
            Lincoln.change_scale(2.2, ScaleAnchor.MIDDLE)
            Lincoln.set_position(68, 78)
            sprites.destroy(Table2, effects.none, 100)
            Table2 = sprites.create(assets.image("""
                    Defense Table
                    """),
                SpriteKind.Table)
            pause(1000)
            sprites.destroy(Lincoln, effects.none, 100)
            sprites.destroy(Table2, effects.none, 100)
            scene.set_background_image(assets.image("""
                Prosecutor Side
                """))
            Lee = sprites.create(assets.image("""
                    Charles Lee Pointing
                    """),
                SpriteKind.Prosecution)
            Lee.change_scale(2.2, ScaleAnchor.MIDDLE)
            Lee.set_position(88, 78)
            Table2 = sprites.create(assets.image("""
                    Prosecutor Table
                    """),
                SpriteKind.Table)
            pause(500)
            game.show_long_text("Charles Lee: The commissions aren't delivered by that branch! How could we trust someone that does not have this simple knowledge!",
                DialogLayout.BOTTOM)
            game.set_game_over_message(False, "This branch enforces the law.")
            game.game_over(False)
    else:
        game.show_long_text("Levi Lincoln: " + Representing, DialogLayout.BOTTOM)
        sprites.destroy(Lincoln, effects.none, 100)
        sprites.destroy(Table2, effects.none, 100)
        scene.set_background_image(assets.image("""
            Judge
            """))
        Marshall = sprites.create(assets.image("""
                John Marshall
                """),
            SpriteKind.Judge)
        Marshall.change_scale(2.7, ScaleAnchor.MIDDLE)
        Marshall.set_position(85, 78)
        Table2 = sprites.create(assets.image("""
            Judge Table
            """), SpriteKind.Table)
        pause(500)
        game.show_long_text("John Marshall: You are representing him, but don't know his name? Get out of my sight.",
            DialogLayout.BOTTOM)
        game.set_game_over_message(False, "Who is the 4th president?")
        game.game_over(False)
sprites.on_destroyed(SpriteKind.Thomas, on_on_destroyed)

def on_a_pressed():
    global gameStart, Jefferson
    if gameStart == False:
        gameStart = True
        sprites.destroy(Title2)
        scene.set_background_image(assets.image("""
            Blank Intro
            """))
        pause(1000)
        game.splash("The year was 1803...", "February 24th.")
        game.splash("You are Levi Lincoln.")
        game.splash(" And you are chosen to ", "represent James Madison.")
        game.splash(" in one of the most ", "influential court cases.")
        game.splash(" In American History.")
        pause(1000)
        scene.set_background_image(assets.image("""
            Filler for Oval Office
            """))
        Jefferson = sprites.create(assets.image("""
                Thomas Jefferson
                """),
            SpriteKind.Thomas)
        Jefferson.set_position(85, 78)
        Jefferson.change_scale(2.7, ScaleAnchor.MIDDLE)
        color.start_fade(color.black, color.original_palette, 2000)
        color.pause_until_fade_done()
        pause(100)
        game.show_long_text("Thomas Jefferson: Ah, there you are Lincoln. As my acting Secretary of State, I'm sure you know about Marbury's lawsuit. I am choosing you to represent Madison in court, as you are also my Attorney General.",
            DialogLayout.BOTTOM)
        pause(1000)
        game.show_long_text("Thomas Jefferson: Are you up for it?", DialogLayout.BOTTOM)
        if game.ask_for_string("YES or NO?") == "YES":
            pause(500)
            game.show_long_text("Levi Lincoln: Yes", DialogLayout.BOTTOM)
            pause(500)
            game.show_long_text("Thomas Jefferson: Good, now get ready to go to the Supreme Court",
                DialogLayout.BOTTOM)
            color.start_fade(color.original_palette, color.black, 2000)
            color.pause_until_fade_done()
            pause(2000)
            sprites.destroy(Jefferson)
        else:
            pause(500)
            game.show_long_text("Levi Lincoln: No", DialogLayout.BOTTOM)
            pause(500)
            game.show_long_text("Thomas Jefferson: You're my Attorney General and won't accept this case? Get out of my sight.",
                DialogLayout.BOTTOM)
            game.set_game_over_message(False, "Why would you say no?")
            game.game_over(False)
    if gameStart == True:
        pass
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

Jefferson: Sprite = None
Branch = ""
Representing = ""
Lincoln: Sprite = None
Lee: Sprite = None
Table2: Sprite = None
Marshall: Sprite = None
Objection_Graphic: Sprite = None
Title2: Sprite = None
gameStart = False
Objection_1 = False
CourtroomStart = False
Objection_1 = False
gameStart = False
scene.set_background_image(assets.image("""
    Title Screen
    """))
game.set_dialog_frame(img("""
    55555..5555555555555555....55555.
    57765555777577757775777555567775.
    57777656767576767675767655777775.
    57767767667676676676766756776765.
    5677676767767767677677675676775..
    .577765777656767776567675667765..
    .556665555555555555555555556655..
    .555555511111111111111115577765..
    55677751111111111111111115766775.
    57766651111111111111111115776675.
    57667751111111111111111115677775.
    57777651111111111111111115566555.
    55566551111111111111111115677775.
    57777651111111111111111115776675.
    57667751111111111111111115666775.
    57766751111111111111111115777655.
    55677751111111111111111115766775.
    57766651111111111111111115776675.
    57667751111111111111111115677775.
    57777651111111111111111115566555.
    55566551111111111111111115677775.
    57777651111111111111111115776675.
    57667751111111111111111115666775.
    57766751111111111111111115777655.
    .567775511111111111111115555555..
    .556655555555555555555555566655..
    .567766576765677767656777567775..
    .5776765767767767677677676767765.
    56767765766767667667676676776775.
    57777755676757676767576765677775.
    57776555577757775777577755556775.
    55555..55555555555555555....5555.
    .................................
    """))
Title2 = sprites.create(assets.image("""
    Title
    """), SpriteKind.Title)
animation.run_image_animation(Title2,
    assets.animation("""
        Title Bounce
        """),
    500,
    True)
game.splash("Please turn caps lock", "on the whole game")