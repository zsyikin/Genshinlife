from adventurelib import *
from colored import stylize, fore
import random

class NATIONS:
    def __init__(self):
        self.regions = ["Mondstadt", "Liyue", "Inazuma", "Sumeru", "Fontaine", "Natlan", "Snezhnaya", "Khaenriah"]

    def Mondstadt(self):
        self.description = Room("""

A peaceful valley of lush, greenery greets your eyes the moment you left the portal. In between large, willowy trees scattered around you, tiny birds chirp and chase each other. Butterflies flutter lazily, barely skimming the sweet-smelling grass, dotted with strange yellow and red flowers.

In the distance, you spot several towers and windmills. That must be the city of Mondstadt.
                                """)
        self.regions.remove("Mondstadt")
        print(self.description)

    def Liyue(self):
        self.description = Room("""You blink as you step through the portal. What greets you is a bird's-eye view of a bustling port city. You look around. You must be standing on a cliffside of a low mountain or a very tall hill. In fact, as you look further, there seems to be more mountains dotting the city background - a stark contrast with the vast, sprawling ocean on the other side.

While both the natural mountains and ocean view are plenty spectacular, your eyes cannot help but be distracted by the hustle and bustle down below. The city is eye-catching, with buildings of intricate architectural design and painted mostly in red or gold. Each structure - from the smallest foodstall, to the imposing mansion carved into the mountains - is a sight to behold.

This is Liyue Harbor - one of Teyvat's most enterprising cities - a wonderful hub of both culture and commerce.
                                """)
        self.regions.remove("Liyue")
        print(self.description)

    def Inazuma(self):
        self.description = Room("""The moment you step through the portal, you are immediately blinded by different shades of pink, purple and violet. As your vision adjusted, you realize that most of these colors come from the plants. Some, like the cherry blossoms, are familiar. But you also catch sight of strange purple weeds and gigantic pink plums dangling from lush, towering trees.

You seem to be standing in the middle of a crossroad. The path behind you goes through a patch of dense pink and teal trees, the dirt path to your left swerves towards what you can see as the sea - a vast expanse of water, reflecting the strange greyish sky above. And finally, to your right is a well worn, cobbled road, where in the distance, you can spot rooftops painted in dark blue and grey. The little bit of buildings you can glimpse seem to be made of decorated wood of dark colors.

Quaint, but beautiful - this must be Inazuma city.
                                """)
        self.regions.remove("Inazuma")
        print(self.description)

    def Natlan(self):
        self.description = Room("""The first thing you notice as your feet left the portal - is the heat. Unbearable, sizzling, desert heat. The sun blazes steadily above, forming heat mirages on the glittering sand dunes below.

And that is literally all there is around you. Sand... Just an endless stretch of golden sea, intersparsed occasionally by a few cacti and craggly little twigs. No matter how far you try to look, there seems to be nothing else in any direction. No buildings, no people, no water. Immediately, you feel the thirst creeping up your throat. The heat is already rendering you slightly dizzy.

You know that Natlan city must not be far, but the prospect of walking around in this hazy heat and the possibility of being lost within the perpetual sand deter you from proceeding further. You decide to turn back into the portal.
                                """)
        self.regions.remove("Natlan")
        print(self.description)

    def Khaenriah(self):
        self.description = Room("""When you leave the portal, you immediately jump back in reflex. It's not hard to see why. In front of you lies a nation of ruins. The sky is an ominous shade of grey with no clouds in sight. The ground is dry and infertile, cracked and scorched in places, perhaps remnants of multiple earthquakes and flash fires. The few trees that survive are hollow and dead. Shadows of their rotting branches swaying eerily in the wind. There are silhouttes of buildings around, but when you try to focus through the gloom, you realize most are crumbling and broken. What is most apparent, however, is that there are all empty - long abandoned by their owners.

It is obvious that you would not find anything here. Khaenriah is a dead city.

With a deep sigh, you turn around and step back into the portal.
                                """)
        self.regions.remove("Khaenriah")
        print(self.description)

    def Sumeru(self):
        self.description = Room("""The portal closes behind you as you step into the sunlight. The humid air clings onto your skin, and everywhere around you, the cheerful hoots and chirps of tropical-looking birds fill the air. The trees, vines and thick vegetations are green and lush, colorful looking fruits and flowers bursting from within the leaves. Sumeru is vibrant and beautiful, even as the smell of danger permeates its jungle.

You cast your eyes further ahead. In the distance, you see a gigantic tree - more than five times the size of the largest tree in your periphery. While the tree itself is already an unusual sight, the multi-tiered majestic buildings winding through its trunk could make any jaw drop.
                                """)
        self.regions.remove("Sumeru")
        print(self.description)

    def Fontaine(self):
        self.description = Room("""The view you see the moment you leave the portal is a wondrous sight. Deep blue sky hangs upon massive flat islands, circling around the largest lake you had ever seen. So large, it might have been an ocean itself. And even though the immaculate view of the bright, fortress city behind you - with its glittering glass towers and white sleek buildings are spectacular enough to distract you, something about the lake pulls you in.

It's sparkling, aquamarine color, and the gentle waves that lap across the pebbled ground beckon you closer, and you gasp when you do. Through the clear water, you can see strange, multi-colored sea animals, schools of unusual-looking fishes, frolicking otters, and even a couple of seals. What shocked you is that some of those creatures seem to be made of metals instead of flesh or scales!

Fontaine is certainly as strange as it is beautiful.
                                """)
        self.regions.remove("Fontaine")
        print(self.description)

    def Snezhnaya(self):
        self.description = Room("""When your feet leave the portal and hit the ground, your vision is immediately assaulted by nothing but blinding whiteness. The moment you realize that the color is because of snow is also when the freezing cold weather catches up to your senses. You immediately start to uncontrollably shiver. Hugging your arms to your body, you scan your surroundings quickly to find shelter.

A sudden blasting sound makes you jump, and you turn around just in time to see a dark grey metal train hurtles by at top speed a few yards from you. Awestruck by its appearance and speed, your eyes follow the direction the train is heading towards, and your jaw drops.

Standing in the near distance among some snowy mountains and hills, is a majestic palace - crystal white and sparkling blue, combined with the metallic hues of the same material making up the train. The same metals also seem to decorate the more industrial looking buildings around the palace. Puffs of smoke stream out from tall chimneys, and if you strain your ears, you can hear the sounds of metals clanging with each other.

You are excited to start your adventure but before you could move a muscle, another loud sound deafens you. This time, its's a terrifying boom, and looking ahead you realize what is making that sound. A gigantic military tank is slowly making its way towards you. Behind it, you can make out more armored vehicles and...people. You gulp once you realize that those people all wear masks and carry guns as well as other odd looking weapons.

With a heavy heart, you realize that Snezhnaya may be a land of steel and frost, but it is also a land of war and military might. You do not belong here, nor would it be wise for you to linger any longer. You dash back to the portal, and with one last look at the billowing snow, you step inside.
                                """)
        self.regions.remove("Snezhnaya")
        print(self.description)



nations = NATIONS()
def main():

    say("""
        --------------------------------------------------------------------------------------------------------------------------------------------
        """)

    global current_age
    current_age = 20
    global current_money
    current_money = 50

    set_context("menu")
    play()


#main menu
@when("play", context ="menu")
def play():
    global current_age
    current_age = 20
    global current_money
    current_money = 50
    print(stylize(f"Current age: {current_age}", fore("blue")))
    print(stylize(f"Current money: {current_money}", fore("green")))
    print()

    menu = Room("""


You are a traveler from another world, visiting the land of Teyvat for the very first time. Your decision as you traverse through this beautiful world may or may not change your life…

Before you step into a portal that will immediately transport you through space and time to this brand new world, you may choose your first destination. Which of these eight nations will you go first?

                """)
    current_room = menu
    set_context("menu")
    print(current_room)
    print()
    print(stylize("[Mondstadt, Liyue, Inazuma, Sumeru, Fontaine, Natlan, Snezhnaya, Khaenri’ah]", fore("red")))


#going to mondstadt
@when("mondstadt")
def enter_mondstadt():
    global current_room
    current_room = "Mondstadt"
    nations.Mondstadt()
    set_context("city.arrival")
    say("""

        You may now choose whether to make Mondstadt your home or to continue your travels.

        """)
    print(stylize("[Stay in Mondstadt, Travel from Mondstadt]", fore("red")))

#going to liyue
@when("liyue")
def enter_liyue():
    global current_room
    current_room = "Liyue"
    nations.Liyue()
    set_context("city.arrival")
    say("""

        You may now choose whether to make Liyue your home or to continue your travels.

        """)
    print(stylize("[Stay in Liyue, Travel from Liyue]", fore("red")))

#going to inazuma
@when("inazuma")
def enter_inazuma():
    global current_room
    current_room = "Inazuma"
    nations.Inazuma()
    set_context("city.arrival")
    say("""
        You may now choose whether to make Inazuma your home or to continue your travels.

        """)
    print(stylize("[Stay in Inazuma, Travel from Inazuma]", fore("red")))

#going to natlan
@when("natlan")
def enter_natlan():
    nations.Natlan()

#going to khaenriah
@when("khaenriah")
def enter_khaenriah():
    nations.Khaenriah()

#going to sumeru
@when("sumeru")
def enter_sumeru():
    global current_room
    current_room = "Sumeru"
    nations.Sumeru()
    set_context("city.arrival")
    say("""
        You may now choose whether to make Sumeru your home or to continue your travels.

        """)
    print(stylize("[Stay in Sumeru, Travel from Sumeru]", fore("red")))

#going to fontaine
@when("fontaine")
def enter_fontaine():
    global current_room
    current_room = "Fontaine"
    nations.Fontaine()
    set_context("city.arrival")
    say("""
                    You may now choose whether to make Fontaine your home or to continue your travels.

        """)
    print(stylize("[Stay in Fontaine, Travel from Fontaine]", fore("red")))

#going to snezhnaya
@when("snezhnaya")
def enter_snezhnaya():
    nations.Snezhnaya()


#staying/settling down in a city
@when("stay in CITY", context="city.arrival")
def stay(city):
    if city == "mondstadt":
        say(f"""As you cross over the stone bridge towards the front gate of the city, you see a little boy standing idly on one side. He does not spare a single glance to you even as you walk right in front of him. You turn back to look ahead and skid to a sudden stop.

In front of you are what seems to be a huge flock of pigeons, pecking on pieces of crumbs on ground, completely obstructing the way ahead. You look around and see another gate through a smaller bridge on the eastern side of the city. But it's a bit far, and you'll have to walk for a while around a lake to do so. What will you do next?

                                                """)
        print(stylize("[Shoo the pigeons away, Kill the pigeons, Go to the other gate]", fore("red")))
    if city == "liyue":
        say("""After descending down the mountain and crossing a large, embellished bridge, you have arrived at the main entrance of Liyue Harbor. The hustle and bustle of the city greets you as walk in and pass by countless stalls and hawkers.

One particular stall seems to have harbored many visitors. Curious, you slip through the crowd and come face to face to an enigmatic man, talking in a booming voice to the crowd, while waving his hands animatedly towards the wares on a table, which appear to be three large chunks of...rock?

You blink in confusion. The rocks are incredibly beautiful though - almost golden in color, with the most mesmerizing hues of shiny orange and yellow within their crystallite cores. The man, seeing your interest and perhaps noticing that you don't quite come from this area, ushers you closer and offers to play a game. The rule is simple; guess which among these rocks contain the purest, most unblemished crystal core. If you choose correctly, the highly valued, expensive rock is yours, and if your choice is wrong, you will have to pay the man $50.

You normally wouldn't pursue gambling in someplace unfamiliar, but you feel lucky today, and something about those beautiful rocks...seem to pull you in. So choose now, which rock would you pick?

            """)
        print(stylize("[The left rock, the middle rock, the right rock]", fore("red")))
    if city == "inazuma":
        say("""It takes a while for you to walk all the way to the city entrance, but the view along the way distracts you enough from your aching limbs. Inazuma city seems to be built along the low slope of a hill. The higher you go, the more prestigous the buildings and establishments.

            You want to trek all the way up to Tenshukaku - the grand residence of Raiden Shogun, Inazuma's exalted leader. But as you pass by the busier, more populated lower street, you can't help but be jostled around by the crowd. Annoyed, you finally acquisce and let yourself be carried to the front of what seems to be the center of the commotion, a...bookhouse?

            Under a sign that reads 'Yae's Publishing House', a young pink-haired woman is handing out leaflets to an enthusiastic crowd. You take one of the leaflets. Under a picture of a beautiful teal-robed blonde woman, large words are printed; 'Take this once-in-a-lifetime chance to meet Miss Hina in person! Meet-and-greet session starts at 2 pm today. Autographed poster costs $10. One photo with Miss hina costs $5'.

            You have no idea who Miss Hina is but it wouldn't really be too bad to just check out the scene. You make your way to the stage where the meet-and-greet session is supposed to be held, but the crowd is too thick it's starting to block the road. Just as you are about to give up and leave, you spot an alleyway next to the building which seem to wind towards the back of the stage. Should you wait or explore the alleyway?

            """)
        print(stylize("[Wait, Go to alley]", fore("red")))
    if city == "sumeru":
        say("""By the time you arrive at the capital city of Sumeru, your senses are already overwhelmed by the vibrant sight, smells and sounds you've encountered on the way there. You may have also glimpsed some strange wild animals, but luckily, none have come close enough.

            You are glad that Sumeru city feels much safer than the wilderness, but you become even more overwhelmed by the atmosphere there. The buildings leave you in awe. Even the smallest residential structure is beautiful; exotic domed roofs, stained glass with flower motifs, vine-covered dark woods - everything is a perfect balance between nature and modernity. Nothing tops the infrastructure of Akademiya buildings though. From your position near the city entrance below, you can see the majestic expanse of white and teal towers and turrets up above.

            One colorful-looking guard at the entrance regals you with a little backstory of Sumeru city. It is a city of wisdom and learning, which makes Akademiya the main governing AND educational body in Sumeru. He recommends you to take a tour in its main building and library, so you set off without haste.

            You get lost though on the way up, which is unsurprising - the paths tend to diverge suddenly and are very winding. You are also easily distracted by the people, shops and wares all around you. You take one wrong turn and arrive in front of a massive door that seems to lead underground. A sign above reads the Grand Bazaar, and you're suddenly tempted, very tempted to enter and check out what's inside. Should you go in or continue your trek to the Akademiya?

            """)
        print(stylize("[Grand Bazaar, Akademiya]", fore("red")))
    if city == "fontaine":
        say("""You stroll along the picturesque beach, pausing sometimes to collect seashells and strange looking rocks and pebbles on the ground. Suddenly, you hear someone calling you from nearby. You walk towards him, appraising him as you do. The man wears a strange bulky suit on top of a smart-looking uniform of some sort, and seems tired and fidgety. He is also holding a large electronic mechanism in his hand and around him, several other large mechanical contraptions are propped on the ground.

            He then introduces himself as a researcher from Fontaine's Research Institute and is here to collect a sunken research material on the seabed. An assistant of his is supposed to be here to dive underwater, while he guides them from land, but the assistance has not showed up. He begs you to help him, promising remuneration if you do. All you have to do is to press some buttons on the electronic remote in his hand, while he does the diving. It seems simple enough, so you agree.

            As he prepares his bulky diving suit though, you realize how exhausted he seems. His movements are slow and sluggish, and you wonder whether he could actually swim well this way. You contemplate offering to replace him as a diver instead. You could swim well and you still have plenty of energy to spare.

            Should you do the swimming, or stay dry on land?

            """)
        print(stylize("[Dive, Stay dry]", fore("red")))

#bad endings
@when("the left rock")
@when("kill the pigeons")
@when("go to alley")
@when("wear uniforms")
@when("green button")
def bad():
    random_paths = ["end", "proceed"]
    if current_room == "Mondstadt":
        say("""The little boy yells in horror over the unnecessary murder. His screams are heard by the guards stationed near the front gates, as well as the other Mondstadt citizens nearby. They all rush to surround you. Some of them try to console the wailing boy, while others reprimand you for the atrocities you've committed. One of the guards grasp your hands behind your back and lead you through the gates.

            You are finally able to view the city of Mondstadt in all its splendor. Too bad you only get a one-way glimpse of it, before being permanently herded into its prison. You try to plead your way out, but apparently, in Mondstadt - the winged city of freedom, killing birds is one of the worst crime one can commit.

            THE END""")
        quit()
    if current_room == "Liyue":
        say("""The rocks all look the same to you. So you ask whether you are allowed to touch them. The man nods and opens his mouth, but before he could utter a single word, you have already grabbed hold of the leftmost rock and lifted it confidently off the table.

            You do not expect how heavy the unassuming rock is, and the moment it is off the table, you lose your balance and stagger backwards. Unfortunately for you, this action causes you to bump againts a decorative lantern standing right next to stall, and you could only watch in horror as the lantern falls with a crash, the fire catching onto the canvas of nearby stalls. Within minutes, a horde of other stalls and merchandise are caught in a blaze, and people scamper around, screaming in fright.

            When the situation has been calmed down by authorities, the seller immediately points at you as the perpetrator, and you are dragged off into prison promptly. Ruining the economic livelihood of the citizens in the city of commerce is a surefire way to get in trouble apparently.

            THE END""")
        quit()
    if current_room == "Inazuma":
        path = random.choice(random_paths)
        if path == "end":
            say("""You slip into the alleyway and is momentarily grateful for the silence and the lack of people. But as you walk deeper into the narrow street, the silence begins to creep you out. The tall buildings crowding you on both sides are blocking most of the sunlight and warmth, and that is perhaps why you are shivering. Certainly not because of that shadow that seems to be following you in your periphery.

                Just as you are about to turn a corner that will lead you to the exit, a rough hand grabs your arm and drags you back. You see a glint of a knife and hear someone demanding you for your money...and well, you already know where this is going.

                Unfortunately, it looks like your adventure in Teyvat ends here...

                THE END""")
            quit()
        else:
            trouble()
    if current_room == "Sumeru":
        path = random.choice(random_paths)
        if path == "end":
            say("""After slipping into one of the Akademiya uniforms, you walk outside with more confidence, albeit still a little cautious. You still are not sure where to go though, so you pick one door at random, thinking you would just hand over the ID card to anyone you meet there. But when you open the door, it's to a large, empty study chamber with a spiral staircase at the end. Curious, you climb the staircase and try to open the door. It is locked, but you still have the ID card with you, so you swipe it on the padlock, and with a soft click, the door swings open.

                You step into an even bigger chamber that seems to have been suspended over what surprisingly looks like a man-made lake filled with a viscous lilac liquid. You look down in awe, trying to see whether anything is inside the water. You think you see a shadow moves underneath the surface, so you crawl down and move closer to the liquid, making sure you keep a distance between it and yourself.

                Without warning, something suddenly jumps out of the water with a splash and hits you in the face. The liquid burns slightly, but what's most concerning is the feel of sharp teeth burrowing into your forearm. You shout in terror and back away. The creature, which resembles a fish, drops back into the water with another splash just as alarms suddenly break out all around you.

                By the time guards come in, you are already disoriented and tired. You watch in a daze as some people in protective suit lift you into a stretcher and into a quarantine room. The next few days pass in a blur, and by the time you regain consciousness, you are still in the quarantine room, now with a few scientists and doctors monitoring you constantly. You are now an experimental subject of the Akademiya, and worse still, are officially under arrest for trespassing private properties. You're not sure what your future brings now, but you will probably have to say goodbye to your free, normal life now.

                THE END""")
            quit()
    if current_room == "Fontaine":
        path = random.choice(random_paths)
        if path == "end":
            say("""You press the green button. Nothing happens at first, but then a great splash emerges from the surface of the water. You are sure now that something is wrong. Fortunately, you remember the researcher's instruction in case of emergency, and using one of his devices in his bag, you are able to make contact with an emergency team. Every second you wait until ther arrive feels like torture, and when a team of helpers approach you, you explain what happened and they immediately dive in to the water.

                Fortunately, the researcher is alive, but is unconscious and injured. Unfortunately though, both of you are arrested for endangering marine environment, unlicensed experimental operation (you), and improper safety conduct (the researcher). You plead guilty in court and are transported to the Fortress of Meropide, Fontaine's underground prison. The whole thing is fast and efficient - as expected of the nation of Justice.

                Your sentence is initially only a month, but in prison, you are quickly tangled up with the wrong people. You find yourselves embroiled in a drug smuggling gang, and continuously get into fights with the inmates. Your sentence is extended multiple times, until you yourself has lost count.

                In the end, you grow too accustomed with life in prison that you no longer feel the need to leave. And so, you remain in the Fortress in Meropide until your end of time.

                THE END.""")
            quit()
        else:
            dialogue_work_1()

#encountering trouble
@when("the middle rock")
@when("go to the other gate")
@when("akademiya")
@when("stay dry")
def trouble():
    if current_room == "Mondstadt":
        say("""You leave the pigeons behind and walk the other way around the lake. It takes a while to get to the other gate, so you quicken your steps, but all of a sudden, a loud piercing cry resounds through the woods nearby.

You rush over quickly, pushing your way through the bushes. What you see stop you in your tracks.

In the middle of the road, lies an overturned carriage full of crates. None of the crates look damaged, but that is the least of your concern, because surrounding them are three hillichurls. These are human-sized monsters, known to cause havoc and steal provisions. Left alone, they are usually harmless, but at the moment this particular group seems unnaturally riled up.
You have no weapon and your martial arts skills are decent at best. A single swipe of their vicious claws could easily tear you apart.

Just as you are deciding whether to leave and call for back up, you spot an old man lying prone on the ground nearby. You dash over to him and try to help him up. But he refuses your help and insist you fight the monsters. Even though blood covered his shirt, and he could barely move, he is only concerned over the merchandise in the crates. What do you do?

            """)
        print(stylize("[Help and run, Fight]", fore("red")))
        set_context("wine")
    if current_room == "Liyue":
        say("""You scrutinize each rock for a moment, before finally picking the middle one. The man pulls out a bottle of liquid from his pocket and deposits a few drops within it onto the exposed core of the middle rock. Immediately, a bright, shimmering light emits from the core, causing gasps of oohs and ahs from the crowd.

            With a slightly disappointed expression, the man announce you as a winner, and offers you the rock to take home. Exhilarated, you try to lift the rock up before realizing that it would not budge. You have underestimated its weight.

            Grinning, the man offers a cart service to transport the rock with a hefty price of $50. Realizing that you have been tricked, you open your mouth to argue, before being cut by a the sudden voice of a man standing next to you. In a single glance you can tell that this man is a very distinguished, well-to-do elder. He offers you a gracious smile and tells you that he will help you transport the rock if you would only help him scrutinize the purity of his own batch of ores. He convinces you that he does not harbor any bad intentions, and simply wants your insight.

            With no other choice, you agree. The man arranges for transportation of your rock and guides you to his own shop - a very luxurious, reputable-looking jewellery store in the center of the city. He shows you his collection of freshly mined stones and rocks and asks you to choose between two similar-looking ores, both a dazzling shade of ocean blue. Choose between Rock no. 1 or Rock no. 2.

            """)
        print(stylize("[one, two]", fore("red")))
        set_context("rocks")
    if current_room == "Inazuma":
        say("""Once in the alley, you feel your muscles relax. It's dimmer here and the noise from the crowd slowly dies down as you leisurely stroll deeper. A door opening to your right startles you from your thoughts, and you freeze as a woman walk out, carrying a wad of bundled up clothes. You immediately recognize her as the pink-haired leaflet lady from before. She doesn't seem to notice you, probably because she is busy laughing rather sinisterly. Before you could do anything else, she is already walking away, still cackling.

            You silently tiptoe to the still open door, debating whether to look inside or not. Before you could decide, a man has already reached out to close the door from the inside. You turn around without thinking and your eyes meet. Immediately, you gasp while he yells in shock. You recognize this person! Teal-colored robes, blonde hair... You lift the leaflet you're still holding up to your eyes and wow, this must be Miss Hina! Hang on... Miss Hina is a man?!

            The 'Miss Hina' in question is so shocked, he stumbles backwards and trips on the hem of his long robes. He yelps in pain as his back hits the floor and your frozen brain reboots itself. You know you're not supposed to stumble across this. Nobody else seems to know that Miss Hina is actually a man, and honestly, you're an outsider - you're not involved in any of this. If you run away now, they won't be able to figure out who you are and you can just pretend you didn't see anything.

            You turn around and take a step away, but the man yells at you to stop. You glance back and realize that he is still sprawled on the ground, tangled up among the elaborate robes. Should you turn back and help him?

            """)
        print(stylize("[Turn back, Run]", fore("red")))
        set_context("hina")
    if current_room == "Sumeru":
        say("""You decide to continue uphill. Within a few minutes, you finally arrive in front of the Akademiya's impressive main entrance. As expected, many students are milling around here, all distinct in their Akademiya standard uniforms. You walk through the front door and is about to head to the information counter when a student crashes into you hard. You both stumble down, papers and files flying everywhere. The student in question immediately yelps in apology, then frantically scurry around trying to collect everything back into her arms. You lean down and help her as much as you can, and finally she straightens up, thanks and apologizes to you again, before rushing away like a hurricane. Everything happens within a span of a single minute.

            You pick yourself up again, and are about to walk away when you notice something the student must've left behind on the floor in her hurry. A student ID card. You quickly swivel around and run after the student, ignoring the large 'ENTRY FOR AKADEMIYA PERSONNEL ONLY' sign nearby. You arrive at a long corridor where you can spot the student disappearing behind a door at the end. You follow her only to find yourself in yet another hallway, and this time you're not sure where to go. You take a gamble and open the first door on your left.

            You immediately realize that you should not be here. Strange gel-like blobs in various colors fill large chambers in the middle of the room, and large machinery and contraptions line the walls. 'Hey!' someone spots you and you jump immediately through the door into the corridor only to catch a glimpse of more people coming into the corridor. Panicked, you reach into the exit door...only to realize that you've walked into the wrong room. Akademiya is as much of a maze as the city street outside apparently.

            The only good thing however, is that this room seems to be nothing more than a storage room. And your eyes widen when you realize that the exact thing this storage room stores are clothes...specifically Akademiya uniform clothes. Now, you could simply turn back and give yourself up to the people outside, explaining that you didn't do anything wrong, or you could be a little daring and put on this Akademiya student facade for a while. The choice is yours...

            """)
        print(stylize("[Wear uniforms, Give yourself up]", fore("red")))
        set_context("akademiya")
    if current_room == "Fontaine":
        say("""Before the researcher dives in, he hands you the electronic remote control and instructs you on what to do. First, you wait until the researcher has reached the location underwater. After he does, he will emit a wireless signal which your remote control will detect, consequently emitting a green light. You will then press the green button. This will act as a switch to the researcher's diving suit, producing electromagnetic waves that will neutralize the radioactive components of the collected materials. Then you press another button to reel the researcher back to the surface automatically.

            In the event of an emergency, the researcher would let out an alarm signal, which will cause red light to light up on your control. In response, you will have to hit the button to automatically reel him back to safety. However, the researcher assures you that the likelihood that something goes wrong is very low and that it is very important that the items be collected this instance.

            Unfortunately, something does go wrong. After ten minutes of diving in, the green light on your control lights up, but just as you are about to react, the red light follows it. A few seconds later, the green light comes back on.

            You are confused and unsure on what button to press next. Did an emergency happen? Or did the researcher simply pressed the wrong button by mistake? Which button should you press as a response?

            """)
        print(stylize("[Red button, Green button]", fore("red")))
        set_context("meropide")

#marriage endings
@when("two")
@when("fight")
@when("turn back")
@when("give yourself up")
@when("red button")
def marriage():
    if current_room == "Mondstadt":
        say("""You take a deep breath and hurl yourself into the fray. You manage to dodge one hillichurl, but the second hillichurl graze your side with its sharp claws. You kick it in retaliation, hard enough to make it fly. You are not so lucky with the third hillichurl. Its club smacks you in the back, and you fall onto the ground, feeling rather dizzy.

Fortunately, your legs catch the hillichurl's legs as well and it falls with you. You manage to wrestle for its club and finally, with a weapon in hand, you are able to fight better. In the end, you are left victorious, but severely wounded. You pass out almost immediately after.

When you wake up, it is to the view of a very luxurious room, with plenty of maids and nurses to heal you to full health, as well as a very grateful wine tycoon. According to him, you had saved him his entire stock of the most expensive exported wine. He insists you lodge with him throughout your stay in Mondstadt.

And you do stay in Mondstadt... For a very long time. After a long while, you gradually become a part of the wealthy wine family. You marry one of the tycoon's children and live comfortably and happily until the end of your time.

THE END
            """)
    if current_room == "Liyue":
        say("""After making your choice, the jewellery shop owner tells you very kindly that the rock you have chosen is not actually the purest version. You tell him that your luck must have ran out. Amused by your answer, the man offers you to for some drinks and conversation.

The two of you talk for a long time until you realize that night has fallen. Before you leave, the man thanks you for spending time with him and tells you a secret; the rock you have won earlier is actually not that valuable. You are understandably shocked by his words. The man calmly explains the differences between different types of pure ores. While the one you chose certainly contained the purest cores, only a small portion of that core exists inside the huge rock. The seller from earlier had conned you by showing you rocks with only a small portion of the cores visible. That way, he could hide the actual full volume of the valuable core.

You are quite upset. Apparently, if you try to sell your winning, the price will be miniscule. Luckily, the jeweller brightens you up by offering to purchase the rock himself with a much higher price. He has enjoyed your company immensely and would be happy to return the favor. Overwhelmed by his kindness, you thank him over and over again.

With the generous purchase, you are able to sustain yourself in Liyue while you look for a job. You settle down comfortably in the city, and continue to visit the jewellery store owner from time to time until you are pretty much part of his family. You also become very accustomed to helping him with his store. Eventually, when he passes away, the childless man leaves his store to you, and you continue to run it successfully, building your own business empire and family in Liyue.

            THE END""")
    if current_room == "Inazuma":
        say("""You halt your steps and walk back to the doorway to help the man. He straightens up but his foot gives way and he crumples back down. Alarmed, you guide him inside into what seems to be a dressing room, and help him inspect his ankle, which has by now, swollen quite a bit. Sighing, he tells you not to worry and that you should leave now before the pink-haired lady comes back.

And you almost do. Before your conscience takes over, and you decide to offer him your help. The least you could do is assist him while he's...crossdressing? After a pause, in which he stares at you with vague skepticism, the man finally agrees. He tells you to retrieve a first aid kit in another room and you watch as he bandages his own foot in a practiced manner. That's when he starts to tell his tale.

During the war of Inazuma a few years ago, he was a general in a resistance group from an island off Inazuma mainland (You can't help but gawk in surprise at this). When the war ended, he retired and decided to work in the city. Unfortunately, work was hard to come by for a soldier in a resistance group and he somehow got tricked by Yae Publishing company into becoming their mascot. He did not expect the popularity though, but by the time he realized it, it was already too late.

You are bemused but at the same time, you cannot help but feel sorry for him. You offer to help him get through today's meet-and-greet, and later on, you accompany him to confront the pink-haired lady. You are both surprised when she relents pretty easily. Exhilarated, the man offers you to return with him to his hometown in Watatsumi Island to meet his family and friends...and well, the rest is history.

Years later, you live with your new family on the peaceful little island. You still haven't stepped foot in Tenshukaku, but you are already living your best life here in Inazuma :)

THE END""")
    if current_room == "Sumeru":
        say("""You decide to do the right thing and surrender yourself. The guards however, are still suspicious after you explain what happened. When you show them the student's ID card, the guards gasp in shock. They immediately immediately use their earpieces to contact someone and then usher you to a conference room to wait.

            You assume that you are there to wait for the student, but to your surprise, the person who enters to meet you is an older man, wise and elegant in his countenance and demeanor. He comes over to you and claps you on the shoulder, voice full of gratitude. He praises you for being upfront and admitting your mistakes, then explains that the student ID actually belongs to his daughter, who is about to do her final thesis presentation today. Without the ID, she would've been late and inaccessible to her own presentation.

            After speaking with you for a while, he invites you to see the thesis presentation and you instantly agree. It's your chance to visit Akademiya's interior after all, this time allowed and accompanied. You therefore spend the next two hours watching the student you met earlier present her dissertation. You may not understand everything she says, but her father generously explains to you as you sit next to him in the auditorium. Finally, the session ends, and the student, now with an official doctorate comes over to thank you again. She and her father also invite you to her celebration dinner at their house that night.

            It isn't until much much later, when you're in the midst of a delicious banquet in a grand residence do you realize that this family is not just a simple Akademiya family. The father turns out to be none other than the Grand Sage of Akademiya, the highest academic position in the organization, perhaps right after Lord Kusanali, their nation's leader. It's hard to acknowledge that after they have been nothing but humble and kind to you.

            And their kindness extends beyond that day as well. Realizing that you are a traveler with no family and place to stay, they offer you a temporary lodging in their residence, which after a few years, becomes a permanent residence for you as you integrate into their family, first as an unofficial employee of the Grand Sage, before eventually marrying one of his children. And so you continue to settle in Sumeru for as long as you live.

            THE END""")
    if current_room == "Fontaine":
        say("""You decide to play it safe and respond to the emergency signal. After pressing the automatic reel in button, you watch with bated breath as the researcher slowly resurfaces. You know something is wrong the moment he does. The man lies weak and barely conscious as you drag him to the shore. You panic, unsure of what to do. Should you call someone else for help?

            The researcher motions weakly to his diving suit, and you realize he wants you to remove it from him. Perhaps, he needs to take a medicine and is unable to do so while still suited up. You fumble for the mechanism to unbuckle the suit only to realize that an electrical failure had occurred within its closed circuit. Your mediocre amount of electronics knowledge managed to bring you to the conclusion that some strong radioactive wave must have fried up the battery pack built into the suit, rendering the whole thing unoperational. Still, you have no idea how to fix it.

            As the man starts gasping inside his helmet, and you are overcome with desperation, you can't help but notice something strange... Some of the strange seashells you have collected on the beach earlier have fallen out of your pocket in your panic, and as if attracted by magnet, they are sticking to the area of the suit where the battery pack is hidden. In a moment of inspiration you take out all your seashell collections and even search for some on the ground nearby, and shakily place them close to the battery.

            Whatever strong electromagnetic waves that those strange seashells produce manage to provide enough energy to the battery, allowing electricity to flow through the circuit. As the mechanism lets out a small beep, you immediately unbuckle the suit and peel it off the researcher. Finally free from his confine, the researcher is able to gain enough energy to retrieve his medicine pack and nullify whatever symptoms he experiences. He also tells you to contact emergency rescue and finally, you are able to heave a sigh of relief.

            Your story doesn't end here. When the research institute higher ups hear the story of what happened, everyone is amazed at your dicovery with the seashells. A new research team is built focusing on this new subject and soon multiple publications emerge describing the unexpected potential of these Fontainian seashells as a electromagnetic field emitter and a capacitor. New elemental reactions are discovered and Fontaine receives a grand reputation for this achievement.

            And...as the accidental founder of this discovery, you are given huge credits and benefits. Sponsors fight for the oppoprtunity to host you indefinitely in Fontaine and you become a public hero. You therefore settle down in Fontaine, living an easy and respectable life until the end of your time. THE END.""")
    quit()

#work ending
@when("the right rock")
@when("shoo the pigeons away")
@when("wait")
@when("grand bazaar")
@when("dive")
def work():
    if current_room == "Mondstadt":
        say("""You walk through the flock of pigeons, flapping your arms and stomping your feet to scare them off. The moment they fly away, the little boy standing to the side yell in outrage. Before you could apologize, he glares at you, then runs away.

            Shrugging, you turn around and head to the front gate. Before you could walk in, the guards stop you. Unfortunately, they had seen a crying little boy pass by and are now incredibly suspicious of you. The guards start to interrogate you, and in a moment of nerves and panic, you answer that you are looking for a job when asked about your intention in the city.

            When they finally let you go, it is with a signed slip of permission to grant you with a working permit in Mondstadt. While you are grateful for that, you realize that you have no choice now but to actually look for job.

            Fortunately, you have plenty of options. You may play it safe and become a staff in a local tavern, or a blacksmith apprentice, or if you're really lucky - work under the richest wine industry in the country. Type 'Give me a job' to see where your fate lands this time...""")
    if current_room == "Liyue":
        global current_money
        current_money -= 50
        say("""The man claps his hands in glee once you've made your choice. It is apparent why a few minutes later after he has proven the low purity of the rock using a testing solution. You have no choice but reluctantly surrender half of your available money to the man.

Disappointed, you trudge away to the nearest restaurant and watch the mouthwatering food served up on the tables. You know you will quickly run out of money if you don't find a way to gain them soon. And you desperately want to try some of the delicious-looking cuisine here.

After walking around the harbor and inquiring at different places, you narrow down your work choices to three options; you can try your luck in the prestigious jewellery store in the city center, or a job in one of the many teahouses here, or perhaps a job at the port. Type 'Give me a job' to see where your fate lands this time...""")
        print(stylize(f"Current money: {current_money}", fore("green")))
    if current_room == "Inazuma":
        current_money -= 50
        say("""You decide to wait, and wait you do. After about twenty minutes, you can finally see the stage properly. Miss Hina had just come out and the meet-and-greet has finally started. You crane your neck trying to see her. Around you, fans and staffs of the publishing house engage each other in conversations and occasionally, you are dragged into them, despite having no real idea what's happening. After what seems like an eternity, you are finally faced with the person herself!

By that point, you have already somehow become a fan of Miss Hina herself thanks to all the excitement around you. So you can't help but flush and gasp when she greets you gracefully. What remarkable beauty! Such radiance! The next thing you know, you are posing in multiple photos with her. Miss Hina shakes your hand and thanks you for coming to see her. You are completely starstruck, and is about to walk away in a daze before someone suddenly taps you on the arm.

'All of that adds up to $50. Please pay now.' You look up into an irritated looking staff, and then down at your arms, where you seem to be cradling an armload of posters, photos and merchandise without even realizing it. Dejected, you pay the money and leave.

Now, you do not have enough money to continue exploring Inazuma. With a sigh, you decide to get a job. You're in luck because after looking around the streets nearby, you are presented with several job vacancies; a guard at the Tenshukaku residence, a staff at the local grocery store, or you could try your luck in Yae Publishing House yourself. You might meet Miss Hina that way! See what job you land by typing 'Give me a job'.""")
        print(stylize(f"Current money: {current_money}", fore("green")))
    if current_room == "Sumeru":
        current_money -= 50
        say("""You do not regret entering the Grand Bazaar. Inside, are even more colorful and aromatic spices, mouthwatering street food, enticing-looking toys and impressive arrays of decorative objects. You approach a nearby stall to inspect the carpets and rugs on sale, but are startled when someone suddenly pops up next you without warning. Despite the way she sneaks up on you, her clothes are flashy and rather expensive-looking. Perhaps because of this, you willingly follow her as she leads you to her own stall at a quiet corner of the bazaar.

            After introducing herself as Dori, she starts a lengthy elaboration on her wares. You are awfully aware of your limited amount of money though, but you have to admit, some of her items are appealing. You take out your wallet but hesitate for a moment. Should you buy this beautiful decorative genie lamp, or that industrial-looking rechargable flashlight? Dori mistakes your silence for indifference, and announces dramatically that she has one last ware to show. But, she leans forward and whispers that it has to be a secret.

            Intrigued, you follow her to a stack of crates at an isolated part of the bazaar and gasp when she lifts a cloth on a cage containing a cat-sized...mushroom? The mushroom wiggles and jumps in the cage, and you're too enthralled to see a moving, animated mushroom for the first time and fail to notice that somehow, the cage door is accidentally opened. Before you knew it, the mushroom has hopped free from its cage and the first thing it does is jump to you and snatch the wallet in your hands with its...mouth?

            What happens next is pandemonium, as you, Dori, and other stall owners attempt to chase and capture the mushroom. Unfortunately, it somehow manages to escape from the bazaar entirely, along with your wallet.

            You are now left completely destitute. Fortunately, Dori is very apologetic and offers to find you the best jobs to help you raise some money here in Sumeru. You'd honestly much prefer she gives you a reimbursement, but finding a job isn't a bad idea either. She offers you several options: you could work under her as a traveling merchant, or settle in the city as a barista at a local cafe. Finally, she also tells you that she has connections to a very well-funded professor in Akademiya and can easily enrol you as a research assistant short-term. To find out, simply type in 'Give me a job'.""")
        print(stylize(f"Current money: {current_money}", fore("green")))
    if current_room == "Fontaine":
        current_money -= 25
        say("""He hands you the diving suit and after making sure you're wearing it properly, the researcher gives you direction on what you are supposed to collect under the water. Once he is assured, he flips the switch on your diving suit and oxygen flows into your helmet. You give the worried man a thumbs up, and dive in.

            For a moment, you are bobbing softly in a standstill, appreciating the view you could not previously see from above. It is a spectacular sight - a colorful menagerie of sea wildlife. You swim towards the location of the materials you're supposed to collect - a large broken submarine, now nothing but a ruin and a habitat for some of the fauna here.

            You poke your head into an opening of the submarine, and is immediately distracted by a strange purple jellyfish bobbing inside. Your appearance must have shocked it, because it lunges straight towards you in an attempt to escape. You back away quickly and crash into a large mechanical gadget on the side of the submarine. Your suit becomes entangled within some sharp shrapnels, but after struggling for a bit, you manage to come free.

            However, you realize in horror that some water has started to leak into some tears in the suit and while it would not affect your oxygen tank, the suit loses its buoyancy and you will soon be weighed down by your waterlogged clothes. You have no other choice but to resurface immediately.

            Understandably, the researcher is incredibly disappointed by both your failure to retrieve his items, and his ruined suit. You offer to pay for his suit, and the two of you finally part way later with your wallet lighter. You sigh loudly. You have not reached the city of Fontaine, but you already have no money, and are very wet. Thankfully, your conversations with the researcher earlier had at least given you some information on what job demands are possible in Fontaine. Field assistant to a researcher is highly needed, as are technicians for the various mechanical machines and buildings in the land. You could take it easy though and apply for a simple clerk job in Fontaine's court.

            To find out what your career will be, type 'Give me a job'.""")
        print(stylize(f"Current money: {current_money}", fore("green")))

#work ending choice
@when("give me a job")
def work_choice():
    jobs_mondstadt = ["blacksmith", "tavern", "winery"]
    jobs_liyue = ["port", "jewellery", "teahouse"]
    jobs_inazuma = ["publishing", "guard", "grocery"]
    jobs_sumeru = ["cafe", "akademiya", "merchant"]
    jobs_fontaine = ["court", "assistant", "technician"]
    if current_room == "Mondstadt":
        job = random.choice(jobs_mondstadt)
    if current_room == "Liyue":
        job = random.choice(jobs_liyue)
    if current_room == "Inazuma":
        job = random.choice(jobs_inazuma)
    if current_room == "Sumeru":
        job = random.choice(jobs_sumeru)
    if current_room == "Fontaine":
        job = random.choice(jobs_fontaine)


    if job == "winery" or job == "jewellery" or job == "publishing" or job == "akademiya" or job == "technician":
        work_1()
    elif job == "blacksmith" or job == "port" or job == "guard" or job == "merchant" or job == "assistant":
        work_2()
    else:
        work_3()

#work endings 1
@when("one")
@when("help and run")
@when("run")
def dialogue_work_1():
    if get_context() == "wine":
        say("""You ignore the man's words and heave him to your back. Without looking behind you, you race away and do not stop until you reach Mondstadt city. The guards immediately help you once you arrive. Both you and the old man are brought to the city church where a healer attends to the old man, and you are given a room to temporarily stay.

A few days later, you decide to visit the old man who has recovered somewhat. Instead of gratitude however, the grumpy man is incredibly irritated at having all of his expensive wine stock in the carriage demolished. He is convinced that even if his life is sacrificed, nothing is more important than his wine. Tired of his complaints, you decide to shut him up by asking him to hire you as his employee as a way to compensate for his loss. The shrewd old man immediately agrees.""")
    if get_context() == "rocks":
        say("""The jewellery store owner is impressed with your choice. He asks you with another batch of ores, and then another, and each time, you seem to have guessed correctly. Looking like a pot of gold has just fallen onto his lap, the owner offers you a job in his store. It is a high paying job, and you will have to be trained a considerable amount. But he is certain with your natural affinity to ores and precious gems, and is very enthusiastic with his offer.

Realizing that you do need money to sustain your life in Liyue, you decide to take the job offer.""")
    if get_context() == "hina":
        say("""You ignore the man and bolt away. You see the end of the alleyway in sight, and speed up. But at the very last moment, a figure appears suddenly, blocking the way out.

You freeze and let out a loud gasp. Standing in front of you is none other than the pink-haired lady herself. She stands there menacingly, a smirk on her fox-like face. You know you've been caught red-handed and trembles as she marches you to her office. What bad luck...this sly lady is Ms. Yae, the owner of Yae Publishing House herself, and after just a few minutes with her, you are already shaking with fear from her imposing personality.

You're too threatened by her that you don't even realize that you have agreed to work for her. At the every least, your work prospect does not include dressing up as a woman, and you'd probably be able to befriend the beautiful Miss Hina this way...even if he is not actually what he looks like""")
    if get_context() == "akademiya":
        say("""After slipping into one of the Akademiya uniforms, you walk outside. You still are not sure where to go though, so you pick one door at random. When you open the door, you immediately freeze in panic. The room is obviously an office - bookshelves decorate most of the walls, and a large mahogany desk sits in the middle of the room with its chair facing straight towards the door. An occupied chair, that is.

            The old woman sitting there does not exclaim in shock when you open the door, instead she looks up, appraises you for a few moments, then beckons you inside. With trembling legs, you close the door behind you. The woman surveys you through her thick glasses and suddenly offers you tea. You try to stammer your explanation as to why you're here, but she only listens until you have taken a sip of your tea. It's chamomile.

            She pulls out a piece of paper and tells you to write 'chamomile' on it - which you do, despite not understanding where this is going. When you hand back the paper, she shakes her head, and gazes at you intently as if trying to read into your mind. Then she repeats her instruction.

            You understand. After a short pause, you take the pen and paper again, this time spelling the word in your own native language - a language from a world beyond this one. The woman smiles once she reads your writing. You are scared, but you understand now that this woman somehow knows you do not come from Teyvat. How does she know that? You have no idea. You are just glad she's not turning you over to the authorities.

            In fact, she does the complete opposite. After handling the matter with the ID card, the strange woman introduces herself as a professor in the Haravatat department - a field that studies languages and semiotics. She has long been aware of the cultures of your world but has never met any traveler from there. Now, in her interest to study your language, she offers you a place in her research team along with lodgings. You don't really have to think long about this. She's an eccentric lady, but this is an opportunity of a lifetime - so you agree.
            """)
    if get_context() == "meropide":
        say("""You press the green button. Nothing happens at first, but then a great splash emerges from the surface of the water. You are sure now that something is wrong. Fortunately, you remember the researcher's instruction in case of emergency, and using one of his devices in his bag, you are able to make contact with an emergency team. Every second you wait until ther arrive feels like torture, and when a team of helpers approach you, you explain what happened and they immediately dive in to the water.

            Fortunately, the researcher is alive, but is unconscious and injured. Unfortunately though, both of you are arrested for endangering marine environment, unlicensed experimental operation (you), and improper safety conduct (the researcher). You plead guilty in court and are transported to the Fortress of Meropide, Fontaine's underground prison. The whole thing is fast and efficient - as expected of the nation of Justice.

            Your crime is still considered light and your sentence is only for six months, so you diligently obey the prison's rule and try your best to get along with everyone. You find that you are quite talented with handling the mechanical and electrical systems in the prison, despite not being a native Fontainian yourselves. Over time, your ability and charisma pay off when the head warden begins to notice you. You are given more challenging tasks in the prison and are rewarded well as an exchange.

            At the end of your six- months stay there, the warden even offers you a job; a permanent position as a technician in the prison. Like many inmates there, you have become accustomed and even liked your life in the prison, so you decide to accept the job.""")

    work_1()

def work_1():
    global current_money
    current_money += 100
    set_context("high_salary")

    if current_room == "Mondstadt":
        print("You begin your work in Dawn Winery, Mondstadt's largest winery. The pay is high, and your lodgings are good. The work can get a little monotonous though.")
    elif current_room == "Liyue":
        print("You begin your work in Mingxing Jewellery, Liyue's best jewellery and souvenir shop. The pay is high, and you are surrounded by luxuries and wealthy clients. You do have to train hard in order to achieve the skill of a master artist though.")
    elif current_room == "Inazuma":
        print("You begin your work in Yae Publishing House as part of the marketing team. Your enthusiasm and devotion to their mascot/idol, Miss Hina is fully appreciated there, and you are rewarded with good pay and plenty of opportunity to obtain her merchandise.")
    elif current_room == "Sumeru":
        print("You begin your work in the Akademiya as part of the research team. Your base salary is already decent, but you also catch up really fast on your studies. Your otherworldly knowledge and experience also serve you well. Due to that, you obtain high reputation and money. You do have to slave away quite a bit. Being a researcher can take a toll to your body and mind.")
    elif current_room == "Fontaine":
        print("You begin your work in the Fortress of Meropide, the infamous prison in Fontaine. Despite the location, your position as a technician offers you money and respect within the staff and inmates. Life can get a little droll in the prison, but at least, you can still leave whenever you want.")

    print("Your next move in your career depends on luck. Type 'Next' to proceed.")
    print(stylize(f"Current money: {current_money}", fore("green")))

#work ending 2
def work_2():
    global current_money
    current_money += 75
    set_context("medium_salary")
    if current_room == "Mondstadt":
        print("You get a job as an apprentice for the taciturn blacksmith, Wagner. Your boss is a struggle to work with and the job is tough, but the pay is satifactory and you get a high sense of accomplishment everytime you improve your skills and forge something.")
    elif current_room == "Liyue":
        print("You get a job building ships down at the port. It's a rough and tumble kind of job, but you gain many friends and associates along the way. Your salary is satisfactory and you learn to love the smell of the sun and sea.")
    elif current_room == "Inazuma":
        print("You get a job as a guard in Tenshukaku residence, the place you wanted to visit in the first place. Guard duty is tough and you have to go through rigorous training. But you do get to occasionally explore the interior of the beautiful, ornate building as part of your duties and patrols.")
    elif current_room == "Sumeru":
        print("You get a job as a merchant for the Lord of Sangemah Bay, Dori. Despite Dori's wealth, you find out pretty soon that Dori is cunning and rather stingy with her money. You are saddled with the tough job of traveling across Sumeru, carting her wares around. You do enjoy the opportunity to explore Sumeru though.")
    elif current_room == "Fontaine":
        print("You get a job as a field research assistant for Fontaine's research institute. It might seem like a grand position, but truthfully, you are nothing but an errandboy for the researchers. You do the tough outdoor jobs for them until you become very familiar with Fontaine's wildlife and landscape.")

    print("Your next move in your career depends on luck. Type 'Next' to proceed.")
    print(stylize(f"Current money: {current_money}", fore("green")))

#work ending 3
def work_3():
    global current_money
    current_money += 50
    set_context("low_salary")
    if current_room == "Mondstadt":
        print("You gain a position as one of the staffs of the Cat's Tail, a bustling cat tavern owned by a fussy, high-maintenance woman. Not only do you need to be considerate to her, you also have to take care of almost a dozen cats with minimal pay. Still...you live a very safe, comfortable life, surrounded by warm cats and friendly neighbors.")
    elif current_room == "Liyue":
        print("You gain a position as one of the staffs of the Heyu Teahouse, located in one of the multi-storeyed buildings of business and commerce. Everyday is a swirl of never-ending activities as you serve customers from all walks of life. Your pay is low but you continuously get to experience the different facets of Liyue's rich culture and entertainment as your teahouse often hosts storytellers, singers and other enjoyable cultural performances.")
    elif current_room == "Inazuma":
        print("You gain a position as one of the staffs of Tsukumomono Groceries, one of the first stores one would see upon entering the city. Because of this, work is always hectic and exhausting. But, your employer and patrons are kind and warm, and you live a secure, safe everyday life there.")
    elif current_room == "Sumeru":
        print("You gain a position as one of the staffs of Puspa Cafe. This reputable business is a hotspot for students and researchers for the Akademiya, and so, you are frequently exposed to wonderful stories of the latest happenings in the world. You do work long hours though because the Akademiya people never seem to rest.")
    elif current_room == "Fontaine":
        print("You gain a position as one of the typewriting clerks in Fontaine. Being a city of Justice, Fontaine frequently has court proceedings, and your job is to type reports and statements for them. It's a bit boring and monotonous, but you get to live a simple, comfortable life within the city walls.")

    print("Your next move in your career depends on luck. Type 'Next' to proceed.")
    pprint(stylize(f"Current money: {current_money}", fore("green")))

#next work level
@when("no")
@when("next")
def next_work():
    promotion = 0
    work_level = ["Promotion", "Death", "Stagnant"]
    if get_context() == "low_salary":
        work_level.remove("Death")
    worklvl = random.choice(work_level)
    if worklvl == "Promotion":
        print("You get a promotion!")
        promotion += 1
    elif worklvl == "Stagnant":
        print("Nothing much changed in your worklife.")
    else:
        print("Oops...you died in the middle of a job errand. Looks like your story ends here today.")
        quit()

    global current_money
    if get_context() == "low_salary":
        current_money = (current_money + 50) + (50 * promotion)
    elif get_context() == "medium_salary":
        current_money = (current_money + 75) + (75 * promotion)
    else:
        current_money = (current_money + 100) + (100 * promotion)

    print(stylize(f"Current money: {current_money}", fore("green")))
    global current_age
    current_age += 10
    print(stylize(f"Current age: {current_age}", fore("blue")))

    if current_money > 200 and current_age > 20:
        print("You have accumulated enough wealth to travel. Would you like to go to another city? [Yes/No]")
    if current_age == 100:
        gameover()


#traveling to another city
@when("travel from CITY")
def next_city_1(city):
    menu = Room(f"""

{city} seems like a wonderful place to visit, but your instinct pulls you to continue traveling instead. You step back through of a familiar-looking portal, awaiting your next destination.

Please choose your next destination:

                """)
    current_room = menu
    print(current_room)
    print(stylize(nations.regions, fore("red")))

@when("yes")
def next_city_2():
    menu_again = Room(f"""

You have stayed for a while now in your current city, you may now choose to visit and live in another nation. Bidding goodbye to your friends, you stand in front of a familiar-looking portal, awaiting your next destination.

Please choose your next destination:

                """)
    current_room = menu_again
    print(current_room)
    print(stylize(nations.regions, fore("red")))

def gameover():
    say("""
    Congratulations! You have reached the ripe old age of 100! Againts all odds, you have survived many hardships and struggles in life.

    Inevitably though, your journey must end. But be assured that irregardless of where it brings you in the end, the life you have experienced so far has been fulfilling and enriching. You may regret the choices you made in the past, but do not underestimate the strength that carries you through them all. Be proud of who you are and of the wisdom you've accumulated from your experiences and accomplishments.

    Thank you for playing this game. And don't forget to give it your best in the real life as well!""")

    quit()




if __name__ == "__main__":
    main()
start()

