namespace SpriteKind {
    export const Title = SpriteKind.create()
    export const Thomas = SpriteKind.create()
    export const Table = SpriteKind.create()
    export const Judge = SpriteKind.create()
    export const Prosecution = SpriteKind.create()
    export const Defendant = SpriteKind.create()
    export const Objection = SpriteKind.create()
    export const B = SpriteKind.create()
}
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    if (Objection_1 == true) {
        music.stopAllSounds()
        Objection_Graphic = sprites.create(assets.image`Objection`, SpriteKind.Objection)
        music.play(music.melodyPlayable(music.smallCrash), music.PlaybackMode.UntilDone)
    }
    if (Objection_1 == false) {
    	
    }
})
sprites.onDestroyed(SpriteKind.Thomas, function (sprite) {
    scene.setBackgroundImage(assets.image`Judge`)
    Marshall = sprites.create(assets.image`John Marshall`, SpriteKind.Judge)
    Marshall.setPosition(85, 78)
    Marshall.changeScale(2.7, ScaleAnchor.Middle)
    Table2 = sprites.create(assets.image`Judge Table`, SpriteKind.Table)
    color.startFade(color.Black, color.originalPalette, 2000)
    color.pauseUntilFadeDone()
    game.showLongText("John Marshall: Good morning, everyone. Be seated. Case number 5-U.S.-137, Marbury v. Madison, is now in session before the Court. I am Judge Marshall presiding. Too bad neither Madison, nor Marbury, could join us today. Can I have the parties please introduce themselves for the record, starting with the plaintiff?", DialogLayout.Bottom)
    pause(500)
    sprites.destroy(Marshall, effects.none, 100)
    sprites.destroy(Table2, effects.none, 100)
    scene.setBackgroundImage(assets.image`Prosecutor Side`)
    Lee = sprites.create(assets.image`Charles Lee`, SpriteKind.Prosecution)
    Lee.changeScale(2.2, ScaleAnchor.Middle)
    Lee.setPosition(88, 78)
    Table2 = sprites.create(assets.image`Prosecutor Table`, SpriteKind.Table)
    pause(500)
    game.showLongText("Charles Lee: I am Charles Lee, representing William Marbury", DialogLayout.Bottom)
    pause(1000)
    sprites.destroy(Lee, effects.none, 100)
    sprites.destroy(Table2, effects.none, 100)
    scene.setBackgroundImage(assets.image`Defense Side`)
    Lincoln = sprites.create(assets.image`Levi Lincoln`, SpriteKind.Defendant)
    Lincoln.changeScale(2.2, ScaleAnchor.Middle)
    Lincoln.setPosition(68, 78)
    Table2 = sprites.create(assets.image`Defense Table`, SpriteKind.Table)
    pause(500)
    game.showLongText("Levi Lincoln: I am Levi Lincoln, representing...", DialogLayout.Bottom)
    pause(500)
    sprites.destroyAllSpritesOfKind(SpriteKind.Defendant)
    Lincoln = sprites.create(assets.image`Levi Lincoln Thinking`, SpriteKind.Defendant)
    Lincoln.changeScale(2.2, ScaleAnchor.Middle)
    Lincoln.setPosition(68, 78)
    Table2 = sprites.create(assets.image`Defense Table`, SpriteKind.Table)
    pause(1000)
    Representing = game.askForString("Who are you representing? Last name.")
    if (Representing == "MADISON") {
        pause(500)
        sprites.destroyAllSpritesOfKind(SpriteKind.Defendant)
        Lincoln = sprites.create(assets.image`Levi Lincoln`, SpriteKind.Defendant)
        Lincoln.changeScale(2.2, ScaleAnchor.Middle)
        Lincoln.setPosition(68, 78)
        Table2 = sprites.create(assets.image`Defense Table`, SpriteKind.Table)
        game.showLongText("Levi Lincoln: James Madison", DialogLayout.Bottom)
        pause(1000)
        sprites.destroy(Lincoln, effects.none, 100)
        sprites.destroy(Table2, effects.none, 100)
        sprites.destroyAllSpritesOfKind(SpriteKind.Table)
        scene.setBackgroundImage(assets.image`Judge`)
        Marshall = sprites.create(assets.image`John Marshall`, SpriteKind.Judge)
        Marshall.changeScale(2.7, ScaleAnchor.Middle)
        Marshall.setPosition(85, 78)
        Table2 = sprites.create(assets.image`Judge Table`, SpriteKind.Table)
        pause(500)
        game.showLongText("John Marshall: The Court has reviewed the pleadings. We are here today on the plaintiff's motion for writ of mandamus to compel the Secretary of State to deliver his commission as a Justice of the Peace for the District of Columbia. Plaintiff, please present your side of the case.", DialogLayout.Bottom)
        pause(1000)
        sprites.destroy(Marshall, effects.none, 100)
        sprites.destroy(Table2, effects.none, 100)
        scene.setBackgroundImage(assets.image`Prosecutor Side`)
        Lee = sprites.create(assets.image`Charles Lee`, SpriteKind.Prosecution)
        Lee.changeScale(2.2, ScaleAnchor.Middle)
        Lee.setPosition(88, 78)
        Table2 = sprites.create(assets.image`Prosecutor Table`, SpriteKind.Table)
        pause(500)
        game.showLongText("Charles Lee: May it please the Court, my client has a legal right to his commission that cannot be ignored by the executive branch. We ask this Court to issue a writ of mandamus to ensure that the laws of this country are followed and that Mr. Marbury receives the office to which he was lawfully appointed.", DialogLayout.Bottom)
        pause(1000)
        sprites.destroy(Lee, effects.none, 100)
        sprites.destroy(Table2, effects.none, 100)
        scene.setBackgroundImage(assets.image`Judge`)
        Marshall = sprites.create(assets.image`John Marshall`, SpriteKind.Prosecution)
        Marshall.changeScale(2.7, ScaleAnchor.Middle)
        Marshall.setPosition(85, 78)
        Table2 = sprites.create(assets.image`Judge Table`, SpriteKind.Table)
        pause(500)
        game.showLongText("John Marshall: The Court will now hear from the government. Mr. Lincoln, you were acting Secretary of State when these commissions were signed. What say you to Mr. Lee's demand? ", DialogLayout.Bottom)
        pause(1000)
        sprites.destroy(Marshall, effects.none, 100)
        sprites.destroy(Table2, effects.none, 100)
        scene.setBackgroundImage(assets.image`Defense Side`)
        Lincoln = sprites.create(assets.image`Levi Lincoln`, SpriteKind.Defendant)
        Lincoln.changeScale(2.2, ScaleAnchor.Middle)
        Lincoln.setPosition(68, 78)
        Table2 = sprites.create(assets.image`Defense Table`, SpriteKind.Table)
        pause(500)
        game.showLongText("Levi Lincoln:  Your Honor, the delivery of commissions is an...", DialogLayout.Bottom)
        Branch = game.askForString("What government branch deliver's commissions?")
        if (Branch == "Executive") {
            game.showLongText("Levi Lincoln:  Executive branch action. The President's decisions in this area are political, and the Court has no power to interfere with the executive branch.", DialogLayout.Bottom)
            sprites.destroy(Lincoln, effects.none, 100)
            sprites.destroy(Table2, effects.none, 100)
            scene.setBackgroundImage(assets.image`Prosecutor Side`)
            Lee = sprites.create(assets.image`Charles Lee Pointing`, SpriteKind.Prosecution)
            Lee.changeScale(2.2, ScaleAnchor.Middle)
            Lee.setPosition(88, 78)
            Table2 = sprites.create(assets.image`Prosecutor Table`, SpriteKind.Table)
            pause(500)
            game.showLongText("Charles Lee: Nonsense! A signed commission is a legal document. We call the witness to the stand to prove these documents exist.", DialogLayout.Bottom)
            pause(1000)
            sprites.destroy(Lee, effects.none, 100)
            sprites.destroy(Table2, effects.none, 100)
            scene.setBackgroundImage(assets.image`Defense Side`)
            Lincoln = sprites.create(assets.image`Levi Lincoln Stumped`, SpriteKind.Defendant)
            Lee.changeScale(2.2, ScaleAnchor.Middle)
            Lee.setPosition(88, 78)
            Table2 = sprites.create(assets.image`Prosecutor Table`, SpriteKind.Table)
            pause(500)
            game.showLongText("Levi Lincoln: Man, this guy's good.", DialogLayout.Bottom)
        } else {
            game.showLongText("Levi Lincoln: " + Branch, DialogLayout.Bottom)
            sprites.destroyAllSpritesOfKind(SpriteKind.Defendant, effects.none, 100)
            music.stopAllSounds()
            Objection_Graphic = sprites.create(assets.image`Objection`, SpriteKind.Objection)
            music.play(music.melodyPlayable(music.smallCrash), music.PlaybackMode.UntilDone)
            pause(1000)
            sprites.destroy(Objection_Graphic, effects.none, 100)
            Lincoln = sprites.create(assets.image`Levi Lincoln Shocked`, SpriteKind.Defendant)
            Lincoln.changeScale(2.2, ScaleAnchor.Middle)
            Lincoln.setPosition(68, 78)
            sprites.destroy(Table2, effects.none, 100)
            Table2 = sprites.create(assets.image`Defense Table`, SpriteKind.Table)
            pause(1000)
            sprites.destroy(Lincoln, effects.none, 100)
            sprites.destroy(Table2, effects.none, 100)
            scene.setBackgroundImage(assets.image`Prosecutor Side`)
            Lee = sprites.create(assets.image`Charles Lee Pointing`, SpriteKind.Prosecution)
            Lee.changeScale(2.2, ScaleAnchor.Middle)
            Lee.setPosition(88, 78)
            Table2 = sprites.create(assets.image`Prosecutor Table`, SpriteKind.Table)
            pause(500)
            game.showLongText("Charles Lee: The commissions aren't delivered by that branch! How could we trust someone that does not have this simple knowledge!", DialogLayout.Bottom)
            game.setGameOverMessage(false, "This branch enforces the law.")
            game.gameOver(false)
        }
    } else {
        game.showLongText("Levi Lincoln: " + Representing, DialogLayout.Bottom)
        sprites.destroy(Lincoln, effects.none, 100)
        sprites.destroy(Table2, effects.none, 100)
        scene.setBackgroundImage(assets.image`Judge`)
        Marshall = sprites.create(assets.image`John Marshall`, SpriteKind.Judge)
        Marshall.changeScale(2.7, ScaleAnchor.Middle)
        Marshall.setPosition(85, 78)
        Table2 = sprites.create(assets.image`Judge Table`, SpriteKind.Table)
        pause(500)
        game.showLongText("John Marshall: You are representing him, but don't know his name? Get out of my sight.", DialogLayout.Bottom)
        game.setGameOverMessage(false, "Who is the 4th president?")
        game.gameOver(false)
    }
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (gameStart == false) {
        gameStart = true
        sprites.destroy(Title2)
        scene.setBackgroundImage(assets.image`Blank Intro`)
        pause(1000)
        game.splash("The year was 1803...", "February 24th.")
        game.splash("You are Levi Lincoln.")
        game.splash(" And you are chosen to ", "represent James Madison.")
        game.splash(" in one of the most ", "influential court cases.")
        game.splash(" In American History.")
        pause(1000)
        scene.setBackgroundImage(assets.image`Filler for Oval Office`)
        Jefferson = sprites.create(assets.image`Thomas Jefferson`, SpriteKind.Thomas)
        Jefferson.setPosition(85, 78)
        Jefferson.changeScale(2.7, ScaleAnchor.Middle)
        color.startFade(color.Black, color.originalPalette, 2000)
        color.pauseUntilFadeDone()
        pause(100)
        game.showLongText("Thomas Jefferson: Ah, there you are Lincoln. As my acting Secretary of State, I'm sure you know about Marbury's lawsuit. I am choosing you to represent Madison in court, as you are also my Attorney General.", DialogLayout.Bottom)
        pause(1000)
        game.showLongText("Thomas Jefferson: Are you up for it?", DialogLayout.Bottom)
        if (game.askForString("YES or NO?") == "YES") {
            pause(500)
            game.showLongText("Levi Lincoln: Yes", DialogLayout.Bottom)
            pause(500)
            game.showLongText("Thomas Jefferson: Good, now get ready to go to the Supreme Court", DialogLayout.Bottom)
            color.startFade(color.originalPalette, color.Black, 2000)
            color.pauseUntilFadeDone()
            pause(2000)
            sprites.destroy(Jefferson)
        } else {
            pause(500)
            game.showLongText("Levi Lincoln: No", DialogLayout.Bottom)
            pause(500)
            game.showLongText("Thomas Jefferson: You're my Attorney General and won't accept this case? Get out of my sight.", DialogLayout.Bottom)
            game.setGameOverMessage(false, "Why would you say no?")
            game.gameOver(false)
        }
    }
    if (gameStart == true) {
    	
    }
})
let Jefferson: Sprite = null
let Branch = ""
let Representing = ""
let Lincoln: Sprite = null
let Lee: Sprite = null
let Table2: Sprite = null
let Marshall: Sprite = null
let Objection_Graphic: Sprite = null
let Title2: Sprite = null
let gameStart = false
let Objection_1 = false
let CourtroomStart = false
Objection_1 = false
gameStart = false
scene.setBackgroundImage(assets.image`Title Screen`)
game.setDialogFrame(img`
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
    `)
Title2 = sprites.create(assets.image`Title`, SpriteKind.Title)
animation.runImageAnimation(
Title2,
assets.animation`Title Bounce`,
500,
true
)
game.splash("Please turn caps lock", "on the whole game")
