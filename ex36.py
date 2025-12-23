# Temple of Ennui: The Search for Exploration

from sys import exit

# Define the start of the game
def intro_text():
    print("\n-=TEMPLE OF ENNUI: The Search for Exploration=-")
    
    print("\nAs the world continues to writhe in the grip of events both terrible and mind-bogglingly stupid,")
    print("you find yourself staring down another night with your ears in headphones, on a virtual tabletop,")
    print("listening to the rando GM you found on an internet message board prattle on about the awesome build")
    print("of his six-class Marty Stu self-insert character. You feel your brain screaming, put yourself on mute,")
    print("and heave a disgusted sigh.")
    print("\nThis is what your life has come to, sitting on conference calls for your mind-numbing IT job, then")
    print("when the workday is over, rotating 90 degrees to sit on mind-numbing conversations that could be")
    print("loosely called \"games\". You need to go touch grass for a bit.")
    
    print("\nFirst you need to get out of this game. How best to do that?")
    
    print("\n1. Fake an illness")
    print("2. Pretend you're having computer issues")
    print("3. Tell everyone exactly what you think of them")
    
    choice = input("\nWell? ")
    # This is one of two ways to get to a peaceful walk to the woods
    if choice == "1":
        print("\nYou ask everyone on the call whether they smell burnt toast, and they start to freak out because")
        print("internet meme. You give a good show of gasping and collapsing on your keyboard, which is probably")
        print("more actual role-playing than you\'ve done in years. You hang up and are finally free!")
        peaceful_walk()
    # This is another of the two ways to get to a peaceful walk to the woods
    elif choice == "2":
        print("\nYou suddenly drop from the call, exit from your chat app, go take a piss, make a sandwich, and")
        print("come back, apologizing and \"wondering\" why you had dropped. You also start to hint that you had")
        print("internet issues earlier that day, which triggers the scripted complaining about [NAME OF INFAMOUS")
        print("ISP]. Having laid the groundwork, you finally just shut the damn thing off, send some fake apology")
        print("texts, and promise to log back on \"as soon as these damn internet issues clear up\". They won\'t.")
        peaceful_walk()
    # This leads you to an encounter with the weeb swordsman Josh
    elif choice == "3":
        print("\nA while ago, you made the unfortunate decision to play virtual tabletop games with some randos you")
        print("found on a message board. Although it was great at first, the novelty quickly wore off as you slowly")
        print("realized these are not great people. You channel all that frustration into one explosive rant, and the")
        print("camera pans out to a view of Earth from space as the shockwave of your tirade explodes in an expanding")
        print("ring of energy, followed by a rapid pan-in to your shitty studio apartment.")
        
        print("\n\"...and fuck your throwaway misogynistic comments. I get that it's 2022, Darren, you shitstain, but")
        print("you wouldn't be able to say 5 percent of this shit to a woman in real life without getting your dick")
        print("kicked off, you fucking \\b\\tard! And another thing...")
        
        print("\nThis goes on for a while, and you feel amazing afterwards.")
        when_nerds_attack()
    # This is a handler for invalid input
    else:
        print("\nYou freeze up and resign yourself to your fate, and that fleeting feeling of wanting to be free is gone")
        print("forever. You continue to soldier through your substandard existence, until one day your soul says \"nuts")
        print("to this, I'm out\". Your body is only discovered when you're late on the rent.")
        death("Next time make a correct decision, dumbass!")
        
# Define the scene that occurs when you leave the virtual tabletop game politely
def peaceful_walk():
    print("\nYou lock the cheap hardboard door to your apartment, walk down the dilapidated stairs, and stroll out into")
    print("the late afternoon, taking care not to accidentally make eye contact with any of the other tenants on the way.")
    print("You are greeted by a vast ocean of asphalt and concrete, and the faint smell of urine and not-so-faint smell of")
    print("low-grade marijuana tickle your nostrils as you wander past several liquor stores, currency exchanges, and")
    print("pawn shops.")
    
    print("\nEventually, the cracked sidewalks and pothole-laden streets give way to a beat-up driveway leading to a couple")
    print("of split-rail fence segments that predate the Civil War era and a graffiti-covered sign that says \"Anderson Woods\".")
    print("This is what passes for green space around here, and though it's only a few steps up from an abandoned lot with a")
    print("gravel path, you can still find some measure of peace here.")
 
    print("\nYou pause for a moment, take a deep, allergen-filled breath, and consider your options.")
    
    print("\n1. Hang out by the picnic tables")
    print("2. Stroll around the trail loop")
    print("3. Go off-trail to somewhere quiet")
    
    choice = input("\nWell? ")
    # This in an unsatisfactory choice that leads to a lukewarm ending
    if choice == "1":
        print("\nYou hang out in the front area by the picnic tables. It gives you some small moments of peace, but it's boring")
        print("as hell and people keep coming up to you asking for money or trying to sell you hard drugs. You return home with")
        print("a vague sense of dissatisfaction, continuing to go through the motions without finding true happiness.")
        death("Next time don't wait on the sidelines, seize the day! Or whatever.")
    # This choice leads to the woods and a slightly longer route to the final scene
    elif choice == "2":
        print("\nYou take a walk around the trail loop, and as your feet start crunching on the gravel, you hear the noise of")
        print("traffic and sirens gradually fade away to be replaced by the sounds of swaying branches and chirping insects.")
        print("Your eyes start to adjust to things besides your screens, and you start to relax.")
        trail_loop()
    # This choice leads directly to the final scene
    elif choice == "3":
        print("\nThough the trail loop is nice, today you need something a little more secluded. You follow it a little ways")
        print("before finding a hole in the chain-link fence and wandering into the dark-green canopy ahead. Once you lose sight")
        print("of the path, you start to panic a little, but you reassure yourself that you used to do this all the time.")
        final_scene()
    # This is a handler for invalid input
    else:
        print("\nYou try to make a choice, but your mind is wracked with indecision, and you end up pacing back and forth")
        print("in front of the entrance gate, oblivious to the driver of the beat-up hatchback that swerves a left without")
        print("slowing down, skids into a wide 90 degree arc, and bludgeons you loose the mortal coil. Now you're a ghost")
        print("that haunts the forest preserve.")
        death("Next time make a correct decision, dumbass!")
    
# Define the scene that occurs when you leave the virtual tabletop game not-so-politely
def when_nerds_attack():
    print("\nYou lock the cheap hardboard door to your apartment, walk down the dilapidated stairs, and stroll out into")
    print("the late afternoon, taking care not to accidentally make eye contact with any of the other tenants on the way.")
    
    print("\nAs you round the cracked sidewalk leading from your building to the street, you encounter a stunted, vaguely")
    print("humanoid shape standing between you and potential serenity. Your heart sinks as your recognize the battered trilby")
    print("(you once made the mistake of calling it a fedora--NEVER AGAIN) and brown duster that was proudly ordered from")
    print("Wish. This is Josh, a member of your gaming group who, much to your regret, recently found out that he lives a few")
    print("blocks away from you, and his monolithic eyebrow is furrowed in anger as he turns his acne-scarred visage toward you.")
    
    print("\nYou silently curse the Internet as he hefts a poorly-made ornamental sword and addresses you in a voice filled with")
    print("phlegm and incel rage.")
    
    print("\n\"You dare insult ME, you cur? Draw steel and prepare to defend yourself!\" He assumes some kind of highly impractical")
    print("fighting stance that he probably saw in a manga. Nevertheless, that crappy sword is made of metal and might hurt.")

    print("\n1. Try to talk him down")
    print("2. Grab a weapon and fight back")
    print("3. Run like hell")

    choice = input("\nHow do you deal with this implacable foe? ")
    # This choice leads to a bad ending
    if choice == "1":
        print("\nYou apologize for your earlier comments, but he demands satisfaction and smashes you in the mouth with the pommel of")
        print("the sword. The resulting dental bills ensure you're going to be picking up overtime for a long, LONG time, which means")
        print("you're back to being stuck at home.")
        death("The pursuit of freedom from rectangular tyrrany isn't for the faint of heart. Next time, stand your ground!")
    # This choice leads to the forest preserve
    elif choice == "2":
        print("\nYou spot one of those wooden stakes with pink paint on one end, likely from one of the many construction projects")
        print("around here that never gets finished. You pull it out of the ground and prepare to fight! Josh sees your resolve,")
        print("considers the possibility of getting stabbed with a piece of dirty wood, and retreats.")
        trail_loop()
    # This choice also leads to the forest preserve
    elif choice == "3":
        print("\nAlthough you're not in great shape, you do make a point of doing physical activity once in a while, so you have no")
        print("trouble leaving this sorry asshole behind. The last you see of him is red-faced, struggling to breathe, and finally")
        print("taking a seat on the sidewalk. The 8th graders hanging out near the liquor store will make short work of him.")
        trail_loop()
    # This is a handler for invalid input
    else:
        print("\nYou pause to consider your options, which causes your opponent to slowly grow angrier. Eventually you hear him")
        print("bellow \"MEN!\" as he takes a couple of awkward sidesteps toward you, and you feel sudden pain explode in the crown")
        print("of your head. Another embarrassing trip to the ER, and now you have to stay home. Doctor's orders.")
        death("Next time make a correct decision, dumbass!")

def trail_loop():
    print("You continue to walk along the trail loop for a while and naturally, your mind begins to wander.")
    
def final_scene():
    print("You come upon a creepy, abandoned, trope-y house deep in the woods.")

# Define what happens when you die
def death(deathtext):
    print(f"\n{deathtext}")
    print("GAME OVER")
    exit(0)

# Start the game from the intro_text function
intro_text()