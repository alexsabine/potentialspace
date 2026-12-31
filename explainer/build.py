# Builds explainer/index.html. Run with python3 build.py
THEMES=[]
def theme(title,intro): THEMES.append(dict(title=title,intro=intro,parts=[]))
def part(id,title,scene,array,demo,now,line,means,lemma,link,model="As proved in a number array",caveat=None):
    THEMES[-1]['parts'].append(dict(id=id,title=title,scene=scene,array=array,demo=demo,now=now,line=line,means=means,lemma=lemma,link=link,model=model,caveat=caveat))

theme("A journey has two measures","We spend much of our lives measuring where people and systems have got to. These four results are about how they got there.")

part("two-rulers","Progress from above, struggle on the ground",
"A child learning to read often gets worse at something before getting better. The school's chart shows a steady climb.",
["Take seven numbered marbles in the wrong order. Any two neighbours that are the wrong way round may change places. Keep going until the line is sorted.",
 "The <b>Eagle</b> counts every pair that is out of order, however far apart. The <b>Mole</b> counts only the neighbouring pairs that are out of order.",
 "Every single move lowers the Eagle's count by exactly one. On the same moves the Mole's count can go up. I call that a setback."],
"eaglemole",
"Anything judged by one overall score tells the Eagle's story. A benchmark does. So does a loss curve, and so does a league table. The Mole's story is just as true and it is not on the chart.",
"One journey, two honest accounts, and only one of them contains the struggle.",
[("Education","A child can be making real progress and going backwards where they stand. A teacher needs both views."),
 ("AI safety and agents","A system scored only from above will always look smooth. Its setbacks have to be asked for."),
 ("Knowing","There is no reading of the line without a ruler, and somebody chose the ruler."),
 ("Being","The setbacks are not in the marbles and not in the ruler. They are in the meeting of the two.")],
r"At every move the Eagle's count \(E\) falls by exactly 1. The Mole's count \(D\) changes by \(-1\), \(0\) or \(1\). Every route from a line \(p\) to the sorted line therefore has exactly \(E(p)\) moves, and on the Eagle's ruler no route has a setback.",
"../proofs/rulers.html#r1")

part("surplus","Surplus is the part of the journey a summary leaves out",
"Two people walk from the same door to the same gate. One goes straight there. The other goes back for a coat. Asked where they are, both say the gate.",
["Watch a count as it travels. To get from 3 down to 0 it needs three steps. If it went up once on the way, it travelled five.",
 "<b>Surplus</b> is the distance travelled beyond what the two ends require. Here it is 2. It is always exactly twice the backtracking.",
 "In the sorting line the Eagle's Surplus is nought on every route. All of the wandering is on the Mole's ruler."],
"surplus",
"We keep careful records of outcomes and almost none of journeys. Surplus is a plain number for how a person, a group or a machine got to where it is. It can be counted, added up and compared.",
"Where you arrived is one fact. How far you travelled to get there is another.",
[("Education","Two children with the same mark may have travelled very different distances for it."),
 ("AI safety and agents","Two systems with the same final behaviour may have reached it by very different paths. Surplus measures the difference."),
 ("Knowing","An end point underdetermines its history. Surplus is the first thing it leaves out."),
 ("Being","A life is not its last position.")],
r"Let \(U\) be the sum of the rises of a sequence \(x\) and \(D\) the sum of its falls. Its Surplus, the distance travelled less the distance between its ends, is \(S(x)=2\min(U,D)\). For a sequence that ends no higher than it begins, \(S(x)=2U\).",
"../proofs/paper3.html#lem:2u")

part("four-rulers","Whether there was a setback depends on the ruler",
"A term's work can look like steady progress on one test, a stall on another and a string of failures on a third. Nothing about the term changed.",
["Every tool brings its own ruler. Swapping neighbours goes with the Eagle's count. Lifting one marble out and putting it back anywhere goes with a count of marbles outside the longest run in order. Swapping any two marbles goes with a count of tangled loops.",
 "Here is one journey watched by four rulers at once. On the first it has no setbacks. On the second it has none and often seems to stand still. On the third it has setbacks, and exactly the same number by every route. On the fourth the number depends on the route.",
 "A line that is one step from order for one tool can be as far from order as possible for another."],
"fourrulers",
"When people argue about whether an AI system, a pupil or an economy is progressing, they are often holding different rulers. The array shows that this is not a muddle to be cleared up. It is built in.",
"A new tool does not only shorten the journey. It changes what counts as distance.",
[("Education","An assessment is a ruler. Change it and the same work turns from progress into setbacks."),
 ("AI safety and agents","Watch a system with more than one measure. Each hides what another shows."),
 ("Knowing","Near and far are not facts about the line alone. They depend on the tool in hand."),
 ("Being","Our tools change what we are able to call a journey.")],
r"Let \(U=n-L\), where \(L\) is the length of the longest increasing run, and \(C=n-c\), where \(c\) is the number of cycles. On any route from a line \(p\), \(E\) never rises, \(U\) never rises and falls at exactly \(U(p)\) of the \(E(p)\) moves, and \(C\) rises at exactly \(\bigl(E(p)-C(p)\bigr)/2\) moves, whatever the route. The number of moves at which \(D\) rises is not fixed by \(p\).",
"../proofs/rulers.html#r1")

part("records","The ruler of perfect progress remembers nothing",
"A doctor's notes record every relapse. A certificate records the day you were declared well. Only one of them could tell your illness from anybody else's.",
["Let each ruler keep a diary, one reading for every move. For six marbles starting fully reversed there are 292,864 different journeys to order.",
 "The Eagle's diary is identical for all of them. It reads 15, 14, 13 and so on down to nought. The Mole's diary tells 5,117 of the journeys apart.",
 "Four rulers together tell 31,398 apart, which is about one journey in nine. A ruler keeps the past only where it shows a setback or a pause."],
"records",
"A trained model is handed on as a set of weights, which is the place where training arrived. A training curve is an Eagle's diary. If we want to know how a system came to be as it is, the wobbles are the only record there is.",
"What accumulates is remembered. What is corrected is forgotten.",
[("Education","A record of smooth attainment says nothing about how a child learned. The detours are the record."),
 ("AI safety and agents","Keep the history of a system's setbacks. A final score cannot be traced back."),
 ("Knowing","Better instruments see further back. No handful of summaries sees all the way."),
 ("Being","The wandering is not noise on top of the journey. It is where the journey is kept.")],
r"The Eagle's record is \(E(p),E(p)-1,\dots,0\) on every route from \(p\), so it tells no two routes apart. An instrument tells two routes apart only if its ruler reads differently on them at some step.",
"../proofs/rulers.html#r3",
caveat="The counts come from listing every journey for six marbles. They are a computation and not a general formula.")

theme("What pooling erases","Much of what we call knowledge is made by putting many accounts together. These results say exactly what goes missing when that is done.")

part("pooling","Everyone moved. The average stood still.",
"Two people reconsider an opinion. One becomes more convinced and the other less, by the same amount. The report says that nothing happened.",
["Two walkers go from the same start to the same end. Each turns back once. At the first step one goes up as the other goes down, and at the second they swap.",
 "Pool them, and the pooled path never turns back at all. Each walker had a Surplus of 2. The pool has a Surplus of nought.",
 "This is exact and general. Pooling never adds Surplus. It removes Surplus at precisely the steps where members moved in opposite directions, and nowhere else."],
"pooling",
"Federated learning, model merging, ensembles and belief sharing between agents all pool. So do opinion polls and school statistics. The pooled view can be perfectly accurate about where things are and still have lost every disagreement that happened on the way.",
"The view from nowhere is not a higher view. It is a view with the journeys taken out.",
[("Education","A class average can sit still while every child in the room is changing."),
 ("AI safety and agents","When agents share beliefs, the group looks calm and sure. Their disagreements were not resolved. They were cancelled."),
 ("Knowing","A pooled record cannot be unpooled. What it removed cannot be got back from it."),
 ("Being","A pooled view is a further thing, held by nobody. Somebody chose what went into it.")],
r"Let paths with weights \(\mu\) have overall displacements that do not take both signs, and let \(m\) be their mean path. Then \[\mathbb{E}_\mu[S]-S(m)=\sum_{k}\Bigl(\mathbb{E}_\mu|\Delta_k|-|\mathbb{E}_\mu\Delta_k|\Bigr)\ge 0,\] and the \(k\)th term is zero exactly when the steps \(\Delta_k\) do not take both signs.",
"../proofs/paper3.html#thm:pool")

part("struggle","Nearly everyone struggles, and the graph says progress",
"We observe many children, put their measurements together and draw a smooth curve. Then we hand the curve to the next child as the normal path.",
["Start six marbles in reverse order and give each of the 292,864 routes home an equal say. On 99.2 per cent of them the Mole meets at least one setback.",
 "Now take the mean of the Mole's count over all of them, move by move. It never rises. Not once.",
 "For long lines and almost any start, the mean path is a path that no single route follows."],
"struggle",
"Developmental norms, learning curves averaged over training runs and the typical trajectory in a report are all made this way. A smooth collective picture is no evidence that the members had a smooth time. It may describe a journey that nobody can take.",
"We may be asking someone to follow a path, made from many journeys, that nobody walked.",
[("Education","The norm is built from children who have already lived their development. It is a consequence of journeys and not a route."),
 ("AI safety and agents","An averaged training curve hides the setbacks of nearly every run that went into it."),
 ("Knowing","A mean of paths need not be a path."),
 ("Being","What is typical of a crowd may be true of no one in it.")],
r"Let \(q_0,\dots,q_L\) be a route from the reversed line of \(n\ge2\) elements chosen with equal weight on routes. Then \(\mathbb{E}[D(q_k)]\) never increases with \(k\). More strongly, \(\mathbb{P}(D(q_{k+1})\ge j)\le\mathbb{P}(D(q_k)\ge j)\) for every \(j\) and \(k\). For \(n\ge4\) there are routes on which \(D\) rises.",
"../proofs/paper3.html#thm:rev",
caveat="The step from marbles to children is an analogy and is not proved. It is a reason to ask how norms are used.")

theme("Mortal and immortal computation","Geoffrey Hinton calls a computation immortal when its weights can be copied onto other hardware. A brain cannot be copied like that, so its computation is mortal. Three results bear on what copying can and cannot do. They are proved in the simplest models I know of observers and of a learner following a moving world, and not in the sorting line.")

part("copies","A million copies is one Eagle with a million eyes",
"A thousand people read the same newspaper and then confer. They become very sure. They have not learned anything the newspaper did not say.",
["What gets copied is the place where the original arrived. A million copies have one history behind them. They begin to differ only through what each then meets.",
 "Suppose two states of the world look exactly alike from where an observer stands. Then no number of readings from that spot, by any number of copies conferring as freely as they like, shifts the odds between those two states at all.",
 "In the worked example, observers at one site can name the hidden state at best half the time, however many they are. Two observers at two different sites manage 81 per cent with one reading each."],
"copies",
"One much discussed picture of the near future is a country of geniuses in a datacentre. The array's question about that country is how many different standpoints it has. Making copies does not raise the number.",
"A thousand copies of a map are not a thousand territories.",
[("Education","A class needs children who see differently. Difference is an instrument and not a problem to be managed."),
 ("AI safety and agents","Copies share blind spots and can fail together. Adding more of them does not help. Adding a different standpoint does."),
 ("Knowing","Evidence gathered from one standpoint cannot settle a question that the standpoint cannot pose."),
 ("Being","A standpoint is a place in the world. In these models there is no knowledge without one.")],
r"Say that an instrument cannot tell \(\theta\) from \(\theta'\) when \(p(o\mid\theta)=p(o\mid\theta')\) for every reading \(o\). If none of a group's instruments can tell \(\theta\) from \(\theta'\), then after any number of readings by any number of members the posterior odds of \(\theta\) against \(\theta'\) are the prior odds. Two groups together can tell them apart as soon as an instrument of either can.",
"../proofs/paper3.html#prop:standpoint",model="As proved in a model of observers and instruments")

part("crowd","The bigger the crowd, the less it can afford to listen to itself",
"A room of able people each attend partly to the world and partly to what the room already believes.",
["Let a pool of learners follow a moving world. Each hears a mixture of the world and of the pool's own last estimate.",
 "There is a largest share of its own voice that the pool can hear and still do as well as it possibly could. With the world's drift and the noise equal, that share is 38 per cent for one learner, 17 for four, 8 for ten and 1 for a hundred.",
 "A pool that hears only itself takes no reading of anything, and its error grows without limit."],
"crowd",
"Models are now trained partly on what models have written, and each generation helps to design the next. This result gives the arithmetic of that loop in its simplest case. The more a collective knows, the smaller the share of itself it can safely take back in.",
"Self-reference sharpens. Only contact distinguishes.",
[("Education","A staffroom, a discipline or a school can become its own main source. The better it is, the less of that it can afford."),
 ("AI safety and agents","There is an exact ceiling on how much of its own output a pool can consume before it falls short of its best, and the ceiling falls as the pool grows."),
 ("Knowing","Agreement reached by listening to one another is not a reading of the world."),
 ("Being","However large the country, there is an outside to it.")],
r"Let \(N\) trackers follow the same quantity with independent noise, each observing \((1-a)(x_t+v_{i,t})+a\,m_{t-1}\), where \(m_{t-1}\) is the mean of their previous estimates. The pool is a single tracker with gain \(K(1-a)\) and noise \(R/N\). It can attain its best error if and only if \(a\le 1-K^{*}(N\rho)\), where \(\rho=Q/R\) and \(K^{*}(\rho)=2/\bigl(1+\sqrt{1+4/\rho}\bigr)\). This largest share falls strictly as \(N\) grows and tends to zero.",
"../proofs/paper3.html#prop:pool",model="As proved in a model of learners following a moving world",
caveat="The limit assumes learners that take their readings at face value. One that knew exactly how much of its input was echo could correct for it.")

part("speed","Thinking faster than you look",
"Somebody rehearses an argument a hundred times before checking a single fact. Each rehearsal shifts it a little. By the end they cannot tell which changes came from the world and which from the rehearsing.",
["A learner follows a moving world through noisy readings. Between readings it revises itself, and each revision adds a little drift of its own.",
 "Nothing it works out from its own state can tell it more about the world than its readings held. Every imperfect revision counts exactly as if the world had moved.",
 "In the paper's example, a hundred revisions to each reading make the error more than six times larger. The weight the learner can give to its own past falls from 90 per cent to 38. Holding the error steady would take about ten times the readings."],
"speed",
"Recursive self-improvement is the idea of a system that works on itself faster and faster. This result is about what such a system knows of a world that keeps moving, and not about how able it becomes. It gives one exact reason to pace self-revision against contact.",
"A loop that outruns its contact with the world is not learning faster. It is forgetting faster.",
[("Education","Rehearsal without fresh experience drifts. Hands-on contact is required by the mathematics and is not a pleasant extra."),
 ("AI safety and agents","Tie the rate of self-revision to the rate of checking against the world. The cost of not doing so can be calculated."),
 ("Knowing","No amount of internal computation adds knowledge of the world beyond what the readings carried."),
 ("Being","A mind is kept in the world by contact and not by its own activity.")],
r"Let the world follow \(x_t=x_{t-1}+\omega_t\) with variance \(Q\), read once in each period with noise of variance \(R\). No state computed from the readings and from independent randomness gives a better estimate than the readings do. If a tracker revises its estimate \(s\) times between readings, each revision adding an independent error of variance \(\sigma^2\), its error is that of a tracker following a world with \(Q\) replaced by \(Q+s\sigma^2\). With no readings the error is unbounded.",
"../proofs/paper3.html#prop:speed",model="As proved in a model of a learner following a moving world")

theme("At the edges","Where does anything new to do come from? In the array it comes from meetings.")

part("edges","Two orders make a disorder",
"Two teams, each running smoothly, are merged. Nobody did anything wrong. There is suddenly a great deal to sort out, and it gets worse before it gets better.",
["Put 5, 6, 7, 8 in front of 1, 2, 3, 4. Each group is in perfect order and alone has no move to make.",
 "Together they have sixteen moves to make. Every one of them exchanges a member of one group with a member of the other. No two members of the same group ever change places, and nothing either group had in order is undone.",
 "There is a price and it is exact. By any route at all, the Mole passes through at least three setbacks, one fewer than the size of the smaller group. A line that refuses every setback cannot move."],
"edges",
"A pattern that looks as though it arrived from outside the groups came from between them. That matters for how we think about teams of people and AI systems working together, and for where we expect anything new to appear.",
"It does not arrive from somewhere else. It is in the meeting.",
[("Education","A group that already agrees has nothing to teach itself. The work is where different groups meet, and it feels like going backwards first."),
 ("AI safety and agents","Similar agents sharpen what they have. New work needs members who differ and a tolerance for temporary loss."),
 ("Knowing","The problem, and the number of setbacks it costs, were in neither group before they met."),
 ("Being","What is made at an edge belongs to neither side. It is made with, and not made by.")],
r"Let a line consist of \(m\) larger values in increasing order followed by \(n\) smaller values in increasing order. No move ever exchanges two members of the same group, and the least number of rises of \(D\) on any route is \(\min(m,n)-1\).",
"../proofs/paper3.html#thm:edge")

part("good-enough","Good-enough adaptation",
"A parent at first meets a baby's every need almost at once. Then, little by little, the parent fails to. Winnicott thought this graduated failure was how a child comes to meet the world.",
["A tutor decides how much of the world to show a learner. Showing only what the learner already expects is perfect mirroring, and nothing is learned. Showing everything at once is more surprise than the learner can bear.",
 "Between the two there is a band. The best course begins by adapting almost completely and then fails the learner a little more at each step until the band is reached.",
 "There is a threshold. A learner who can bear less surprise than the world moves in a single step never reaches the band, and settles short of what could have been known."],
"band",
"How should a person be taught by an AI tutor, and how should an AI system be taught by people? Both questions need an account of how much to protect a learner from the world. Here is one that can be calculated.",
"Being met perfectly and being met not at all come to the same thing. Growth needs a near miss.",
[("Education","Graduated failure is not a kindness added to teaching. It is the shape of the best path."),
 ("AI safety and agents","Training that never lets a system be wrong and training that overwhelms it both fail, for reasons that can be stated exactly."),
 ("Knowing","There is a least amount of surprise without which a moving world cannot be followed."),
 ("Being","A self that is only ever mirrored has nothing to become.")],
r"A tutor shows \(y=\hat x+\varepsilon\,(x+v-\hat x)\), and the learner tolerates a root mean square surprise of at most \(\tau\). At error \(P\) a failure \(\varepsilon\) is tolerable exactly when \(\varepsilon\le\tau/\sqrt{P+Q+R}\), and it allows the best step exactly when \(\varepsilon\ge(P+Q)/(P+Q+R)\). If \(\tau>\sqrt Q\) the best tolerable course reaches the band in finitely many steps, with the failure rising at every step until it does. If \(\tau<\sqrt Q\) a learner who starts outside the band never enters it.",
"../proofs/pedagogy.html#t5",model="As proved in a model of a tutor and a learner",
caveat="This models adaptation between a carer and a child. It is not a model of what Winnicott called potential space, which concerns play and creative living. Nothing on this page models where the new comes from.")

part("ruler-yields","The Mole can change the Eagle",
"A teacher marks to a scheme. A pupil's answer does not fit it and is plainly good. Either the pupil changes the answer or the teacher changes the scheme.",
["So far the ruler stayed fixed and the line did all the adjusting. Now let either give way. When two neighbours disagree with the ruler, they may change places, or the ruler may change its mind about those two.",
 "Giving way costs no time and saves none. Every run takes exactly as many steps as there were disagreements at the start, whoever yields.",
 "They always end agreed. What they agree on can be an order that neither began with and that does not lie between them."],
"yield",
"We are building systems whose objectives are shaped by what they meet, and that in turn shape what we ask of them. In the array, an objective that can be revised by the thing it measures always ends in agreement with it. Agreement alone says nothing about where the two have ended up.",
"A ruler is not above the thing it measures.",
[("Education","When teacher and learner both adjust, they can arrive somewhere neither had in mind. That is not a failure of the plan."),
 ("AI safety and agents","Alignment by mutual adjustment guarantees agreement and does not guarantee its content."),
 ("Knowing","A standard that learns from its cases is changed by them in more places than one."),
 ("Being","The outcome is made with both. Every outcome here was still on a list that existed beforehand, so this is adjustment and not creation.")],
r"Let a ruler be a ranking of the items. At a neighbouring pair that is out of order, either the two items change places or they exchange ranks. Every run has exactly \(E(p)\) steps and ends with the line in order by the final ruler. Every line between \(p\) and the first ruler's aim is a possible ending, and an ending need not lie between. When two items whose ranks differ by \(g\) exchange ranks, the ruler changes its verdict on exactly \(2g-1\) pairs.",
"../proofs/rulers.html#r4")

theme("Time","Three results about pasts, futures and the direction between them.")

part("mirror","The past has a mirror",
"Looking at a half-tidied room, you can ask how many ways it might have got like this, and how many ways there are to finish.",
["Take any line and count the histories by which it could have been reached from the fully reversed line.",
 "Now swap its largest value for its smallest, its second largest for its second smallest, and so on. Count the routes home from the line you get.",
 "The two collections match one for one, and setback for setback, in reverse. For one line of six there are 48,048 of each."],
"mirror",
"We often talk as if a present state carried its past inside it. Here a state carries a whole family of possible pasts, and that family has the same shape as another state's possible futures. Which past actually happened is not in the state.",
"The possible pasts of one state are the possible futures of another.",
[("Education","Where a learner is now is compatible with many stories of how they got there. Ask before assuming."),
 ("AI safety and agents","A system's present state does not say how it was reached. If that matters, it has to be recorded separately."),
 ("Knowing","A state lets go of its history. Only the set of possible histories can be read from it."),
 ("Being","The past that happened is one among many that the present allows.")],
r"Let \(q\) be a line and \(q'\) its complement, in which each value \(v\) is replaced by \(n+1-v\). There is a one-to-one correspondence between histories from the reversed line to \(q\) and routes from \(q'\) to the sorted line, under which the successive changes of \(D\) along the route are those along the history in reverse order.",
"../proofs/paper3.html#thm:mirror")

part("time","An arrow of time needs memory and contact",
"Film a learner following its world, then run the film backwards. Can you tell which way is forwards?",
["If the learner takes nothing from the world, you cannot tell. If the learner keeps nothing of its own past and is simply overwritten by each new reading, you cannot tell either.",
 "Only a learner that both remembers and meets something has a direction in time.",
 "For the learner that learns best, the size of the arrow is the weight on what is new multiplied by the weight on what is kept. It is greatest when the two are equal, and it can never exceed a quarter."],
"arrow",
"Does an AI system have a history, or only a state? The array gives a sharp way of asking. A system that only consults itself and a system that only reacts are both timeless, in the exact sense that their film looks the same in either direction.",
"The direction of time is not in the learner and not in the world. It is in their relation.",
[("Education","Learning that is all repetition and learning that is all novelty are alike in one respect. Neither has a story."),
 ("AI safety and agents","An agent with a real history needs retained memory and fresh contact together. Either alone gives none."),
 ("Knowing","The past is kept in where a learner now stands, and only if it has both been somewhere and held on to something."),
 ("Being","Perfect mirroring and perfect isolation are both outside time. Time is what lies between them.")],
r"Let a learner \(L_t=f(L_{t-1},X_t,\xi_t)\) follow a steady world \(X_t\) that is the same in law backwards and that it does not affect, with noise and starting value independent of the world. The film \((X_t,L_t)\) is the same backwards if \(f\) does not depend on \(L_{t-1}\). If \(f\) does not depend on \(X_t\), it is the same backwards exactly when the learner's own steady process is. For a tracker with gain \(g\) the arrow is \[\sigma(g)=\frac QR\cdot\frac{(1-g)^2}{g}\quad(0<g<2),\] which is zero only at \(g=1\), and \(\sigma(0)=0\). At the best gain \(K\) it equals \(K(1-K)\le\tfrac14\).",
"../proofs/arrow.html#t5",model="As proved for any learner, and computed in a number array",
caveat="That memory and contact together are enough for an arrow is shown by exact calculation in two models, one of them the sorting line. It is not proved in general.")

part("open-box","Leave the lid off",
"Every result so far began with all the marbles already in the box. Real lives do not start with everything present.",
["Leave the lid off, so that something new may arrive at any moment, anywhere in the line.",
 "The past becomes finite and settled. A line of five has had exactly five arrivals, and the number of its possible pasts can be counted. The future becomes unbounded. Nothing is ever finished, not even a line in perfect order.",
 "A new arrival costs exactly its distance from where it belongs. Arriving in its own place costs nothing. As a line tidies itself, the number of its possible pasts only ever grows."],
"openbox",
"Is the future already written, or does the world grow? The array cannot settle that. It does show what each answer would look like, and it shows one asymmetry very plainly. A single surprise proves a system's map was incomplete. No amount of watching can prove it complete.",
"Openness can be shown. Closure cannot.",
[("Education","Meet a learner near where they are. What lands far from where it belongs costs its distance."),
 ("AI safety and agents","No test suite can show that a system has met everything it will meet. One counterexample can show that it has not."),
 ("Knowing","Order is where the most histories meet and can no longer be told apart."),
 ("Being","A model can say what follows if the world is open. It cannot say that the world is open. I wrote the rule for what may arrive, so even this box has a lid one level up.")],
r"Let a step be a move or the arrival of a new item at any place with any rank. Every past of a line of length \(m\) has exactly \(m\) arrivals and at most \(m(m-1)/2-E\) moves, so its pasts are finite in number. Every line has a step open to it. There is no map of the lines to themselves that turns every step round. Every move strictly increases the number of pasts, and the reversed line has exactly one. An arrival into a line in order, with \(p\) items to its left and \(r\) items smaller, creates exactly \(|p-r|\) pairs out of order.",
"../proofs/arrow.html#t6")

head='''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Eagle and the Mole, explained &middot; Potential Space</title>
<meta name="description" content="What a row of numbers can prove about learning, copies, groups and time, and why it matters for 2027.">
<link rel="icon" type="image/png" href="../favicon.png">
<link rel="apple-touch-icon" href="../favicon.png">
<link rel="stylesheet" href="../style.css">
<link rel="stylesheet" href="explainer.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
</head>
<body>
<main class="wide">
  <header>
    <p class="kicker"><a href="../">potentialspace.ai</a></p>
    <h1>The Eagle and the Mole</h1>
    <p class="lede">What a row of numbers can prove about learning, copies, groups and time.</p>
    <p class="by">Alexander Sabine</p>
  </header>

  <section>
    <h2>Start here</h2>
    <p>Everything on this page happens in a row of numbers. Picture numbered marbles in a line, in the wrong order. Any two neighbours that are the wrong way round may change places. Nobody is in charge, and in the end the line is sorted. The idea comes from the self-sorting arrays of Zhang, Goldstein and Levin.</p>
    <p>The <b>Eagle</b> and the <b>Mole</b> are two ways of measuring that line. The Eagle looks down from above and sees every pair at once. The Mole lives in the line and can only compare neighbours. They are not characters. They are rulers, and they tell different true stories about the same journey.</p>
    <p>A row of numbers is a very small world. That is its strength. It is small enough for things to be <em>proved</em>, for lines of any length, with no statistics and no room for argument about the data. What is proved there is not nothing. It shows that certain things must happen, in the simplest place where they can happen at all.</p>
  </section>

  <section>
    <h2>What the row of numbers shows</h2>
    <ol class="claims">
      <li><b>Progress seen from above can be struggle on the ground.</b> Both accounts are true, and only one of them contains the setbacks.</li>
      <li><b>The measure that shows perfect progress keeps no memory of the journey.</b> History is kept only where there were setbacks.</li>
      <li><b>Pooling many journeys erases exactly the moments when they disagreed.</b> The pooled path can be one that nobody walked.</li>
      <li><b>Copies sharpen and do not distinguish.</b> A million copies of one standpoint cannot see what that standpoint cannot.</li>
      <li><b>A loop that revises itself faster than it meets the world forgets faster.</b> It does not learn faster.</li>
      <li><b>New work appears where different groups meet.</b> It was in neither of them, and it costs setbacks that no route avoids.</li>
      <li><b>A direction in time needs memory and contact together.</b> A learner that only mirrors and a learner that only consults itself are both timeless.</li>
    </ol>
    <p class="note">The first, second and sixth are proved in the sorting line itself. The third is proved for any paths at all. The fourth, fifth and seventh are proved in the simplest models I know of observers and of a learner following a moving world. What any of this means for children, for AI or for anything larger is my reading, and each part below says where the proof stops.</p>
  </section>

  <section>
    <h2>Why this matters for 2027</h2>
    <p>A great deal of thinking is about to be done by AI systems that are copies of a few originals, that pool what they find, and that are used to improve themselves. Each of those three things has an exact counterpart in the row of numbers.</p>
    <p>A copy carries the place where its original arrived and not the journey that led there. A pool is an Eagle. It is smooth and sure, and it has lost the disagreements of its members. A system that works on itself between one look at the world and the next cannot tell its own churn from a change outside.</p>
    <p>So the old question of the Eagle and the Mole is now a practical one. What does a view from above not know about the ground? Who bore the setbacks that the summary leaves out? How many different standpoints does a crowd of copies really have? Can a mind that speeds up keep hold of a world that does not? None of these is settled by a row of numbers. Each of them can be asked there with complete precision, and that is a place to start.</p>
    <p>It is also two hundred years since the death of William Blake, who asked in the motto to <em>The Book of Thel</em> whether the Eagle knows what is in the pit, or whether you should go and ask the Mole.</p>
  </section>

  <nav class="toc" aria-label="Parts of this page"><h2>The parts</h2><ol>
'''
toc=""; body=""; n=0
for th in THEMES:
    body+=f'\n  <section class="theme">\n    <h2>{th["title"]}</h2>\n    <p>{th["intro"]}</p>\n  </section>\n'
    for s in th['parts']:
        n+=1
        toc+=f'    <li><a href="#{s["id"]}">{s["title"]}</a></li>\n'
        body+=f'''
  <section class="part" id="{s["id"]}">
    <p class="num">{n:02d}</p>
    <h2 class="title">{s["title"]}</h2>
    <p class="scene">{s["scene"]}</p>
    <h3>In the row of numbers</h3>
'''
        for p in s["array"]: body+=f'    <p>{p}</p>\n'
        body+=f'    <figure class="demo" data-demo="{s["demo"]}" aria-label="A moving picture of what the text above describes."></figure>\n'
        body+=f'    <h3>Why it matters now</h3>\n    <p>{s["now"]}</p>\n    <p class="pull">{s["line"]}</p>\n'
        body+='    <dl class="means">\n'+"".join(f'      <div><dt>{a}</dt><dd>{b}</dd></div>\n' for a,b in s["means"])+'    </dl>\n'
        if s["caveat"]: body+=f'    <p class="note">{s["caveat"]}</p>\n'
        body+=f'''    <details class="lemma">
      <summary>The lemma. {s["model"]}</summary>
      <p>{s["lemma"]}</p>
      <p class="status"><span>Proof written</span><span>Checked by computer</span><span>Read independently</span><a href="{s["link"]}">Read the proof</a></p>
    </details>
  </section>
'''
tail='''
  <section>
    <h2>Where I stand</h2>
    <p>This part is interpretation, and I hold it as a teacher and not as a mathematician.</p>
    <p>Some propose that the patterns we find in living and learning systems arrive from a &ldquo;Platonic space&rdquo; of forms. The array suggests something nearer to hand. The setbacks exist on the Mole's ruler and not on the Eagle's, for the same marbles making the same moves. Whatever skill we read in the way a line gets through its setbacks is therefore not inside the marbles, and it did not come to them from elsewhere. It is in the coupling of a ruler with the line.</p>
    <p>The same holds one level up. Two ordered groups met, and a problem appeared that neither contained. It looked as though it had arrived from outside. It came from between them.</p>
    <p>The theorems themselves are found and not chosen. I could not have made them come out otherwise. Each was found only after somebody had made a ruler. So the mathematics does not decide between a pattern that comes from between and a pattern that comes from beyond. What I can say is narrower. In every case here, what seemed to arrive from outside is accounted for in full by what met.</p>
    <p>A map of a &ldquo;Platonic space&rdquo; is, I think, a map of what its makers' histories made together, drawn with rulers that somebody chose. What appears timeless may be something whose time has become invisible.</p>
  </section>

  <section>
    <h2>What is not claimed</h2>
    <p>Nothing here says where anything new comes from. In every model on this page the possibilities were listed before the journey began.</p>
    <p>Nothing here is a prediction about any real AI system or any real child. These are the simplest cases I know in which the questions can be stated and proved.</p>
    <p>Nothing here has been peer reviewed. Each proof has been written out, checked by computer and read by an independent reader, and the notes of that reading are on the proof pages.</p>
    <p><a href="../#proofs">All the proofs</a> &middot; <a href="../proofs/all-proofs.zip">Everything as one download</a> &middot; <a href="../">Home</a></p>
  </section>

  <footer>
    <p><img class="cmark" src="../ball.png" alt="&copy;" title="Copyright" width="14" height="14">2026 Alexander Sabine</p>
  </footer>
</main>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
<script defer src="explainer.js"></script>
</body>
</html>
'''
open('index.html','w').write(head+toc+'  </ol></nav>\n'+body+tail)
print(n,"parts")
