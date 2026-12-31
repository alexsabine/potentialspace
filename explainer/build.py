# Builds explainer/index.html from the sections below. Run: python3 build.py
S=[]
def sec(id,title,demo,body,means,lemma,link,caveat=None):
    S.append(dict(id=id,title=title,demo=demo,body=body,means=means,lemma=lemma,link=link,caveat=caveat))

sec("two-rulers","Two rulers for one journey","eaglemole",
["Take a line of numbered marbles in the wrong order. Let any two neighbours that are the wrong way round change places, again and again, until the line is sorted. That is the whole machine.",
 "Now watch it with two rulers. The <b>Eagle</b> looks down from above and counts every pair that is out of order, however far apart. The <b>Mole</b> lives in the line and can only compare neighbours, so it counts the neighbouring pairs that are out of order.",
 "Press play. The Eagle's count drops by one at every move and never turns back. The Mole's count wanders. Sometimes a move that the Eagle calls progress leaves the Mole worse off than before. I call that a setback. Same marbles, same moves, two honest stories."],
[("Education","A child's progress can be real and still look like going backwards from where the child stands. Both views are true. A teacher needs both."),
 ("AI safety and agents","A system judged only by a global score will show smooth progress. The setbacks that the system itself would report are invisible on that score."),
 ("Knowing","What you see depends on the ruler you brought. There is no reading of the line without one."),
 ("Being","The setbacks are not in the marbles and not in the ruler. They are in the meeting of the two.")],
r"At every move the Eagle's count \(E\) falls by exactly 1. The Mole's count \(D\) changes by \(-1\), \(0\) or \(1\). So every route from a line \(p\) to the sorted line has exactly \(E(p)\) moves, and on the Eagle's ruler no route has a setback.",
"../proofs/rulers.html#r1")

sec("four-rulers","Setbacks belong to the ruler","fourrulers",
["Two rulers are only a start. Every tool brings its own. If you may lift one marble out and put it back anywhere, the natural count is how many marbles are outside the longest run already in order. If you may swap any two marbles, it is a count of tangled loops.",
 "Here is one journey watched by four rulers at once. On the first it has no setbacks. On the second it has none either, though it seems to stand still most of the time. On the third it has setbacks, and exactly the same number whichever route is taken. On the fourth the number of setbacks depends on the route.",
 "So whether a journey has setbacks at all, and whether they depend on the path, is decided by the ruler."],
[("Education","An assessment is a ruler. Change the assessment and the same term's work turns from steady progress into a stall, or into a string of setbacks."),
 ("AI safety and agents","Any single measure of progress hides setbacks that another would show. Watch a system with more than one."),
 ("Knowing","Near and far depend on the tool. A line that is one step from order for one tool is as far away as it can be for another."),
 ("Being","A new tool does not only shorten the journey. It changes what counts as distance.")],
r"Let \(U=n-L\), where \(L\) is the length of the longest increasing run, and \(C=n-c\), where \(c\) is the number of cycles. On any route from a line \(p\), \(E\) never rises, \(U\) never rises and falls at exactly \(U(p)\) of the \(E(p)\) moves, and \(C\) rises at exactly \(\bigl(E(p)-C(p)\bigr)/2\) moves, whatever the route. The number of moves at which \(D\) rises is not fixed by \(p\).",
"../proofs/rulers.html#r1")

sec("records","The ruler of perfect progress remembers nothing","records",
["Suppose each ruler keeps a diary, one reading for every step. Afterwards, how many different journeys could each diary tell apart? For six marbles starting fully reversed there are 292,864 possible journeys.",
 "The Eagle's diary is the same for every one of them. It reads 15, 14, 13 and so on down to nought, whichever way the line went. The Mole's diary tells 5,117 journeys apart. Several rulers together do better still, and even all of them together recover only about one journey in nine.",
 "A ruler keeps the past only where it shows a setback or a pause. The wandering is not noise. It is where the history is kept."],
[("Education","A record of smooth attainment tells you nothing about how a child learned. The detours are the record."),
 ("AI safety and agents","Logging only a loss curve throws away the history of how a system came to behave as it does. Keep the wobbles."),
 ("Knowing","Better instruments see further back. No finite set of summary instruments sees all the way."),
 ("Being","What accumulates is remembered. What is corrected is forgotten.")],
r"The Eagle's record is \(E(p),E(p)-1,\dots,0\) on every route from \(p\), so it tells no two routes apart. An instrument tells two routes apart only if its ruler reads differently on them at some step.",
"../proofs/rulers.html#r3",
"The counts in the picture come from listing every journey for six marbles. They are a computation and not a general formula.")

sec("pooling","Averaging erases the journey","pooling",
["Two walkers go from the same start to the same end. Each turns back once on the way. At the first step one goes up as the other goes down, and at the second they do the reverse.",
 "Now average them. The average never turns back at all. Nobody's path was made smoother. Two opposite movements were set against each other and cancelled.",
 "This is exact. Pooling never adds wandering, and it removes wandering at precisely the steps where the members were moving in opposite directions. For almost every starting line, the average path is one that no single walker ever walks."],
[("Education","The average learner is nobody. A curriculum built for the average is built for a path no child takes."),
 ("AI safety and agents","When many agents share and average their beliefs, the group looks calm and sure. Their disagreements have not been resolved. They have been erased."),
 ("Knowing","A pooled record cannot be unpooled. The differences it removed cannot be got back from it."),
 ("Being","The view from nowhere is not a higher view. It is a view with the journeys taken out.")],
r"Write \(S\) for the Surplus of a path, the distance it travels beyond what its two ends require. For paths with weights \(\mu\) whose overall displacements do not take both signs, and their mean path \(m\), \[\mathbb{E}_\mu[S]-S(m)=\sum_{k}\Bigl(\mathbb{E}_\mu|\Delta_k|-|\mathbb{E}_\mu\Delta_k|\Bigr)\ge 0,\] and the \(k\)th term is zero exactly when the steps \(\Delta_k\) do not take both signs.",
"../proofs/paper3.html#thm:pool")

sec("edges","Learning happens at the edges","edges",
["Put 5, 6, 7, 8 in front of 1, 2, 3, 4. Each group is in perfect order and has no move to make by itself. Put them together and there is suddenly a great deal to do.",
 "Watch which marbles change places. Every exchange is between a member of one group and a member of the other. No two members of the same group are ever exchanged, and what was in order stays in order.",
 "There is a price, and it is exact. However the crossing is done, the Mole must pass through at least three setbacks here, one fewer than the size of the smaller group. A line that refuses every setback cannot move at all."],
[("Education","A group that already agrees has nothing to teach itself. The work is where different groups meet, and it will feel like going backwards before it feels like progress."),
 ("AI safety and agents","Teams of similar agents sharpen what they have. New distinctions need members who differ, and a tolerance for temporary loss."),
 ("Knowing","What is made at an edge belongs to neither side. The number of setbacks was in neither group before they met."),
 ("Being","It does not arrive from somewhere else. It is in the meeting.")],
r"Let a line consist of \(m\) larger values in increasing order followed by \(n\) smaller values in increasing order. No move ever exchanges two members of the same group, and the least number of rises of \(D\) on any route is \(\min(m,n)-1\). For \(k\) such groups of sizes \(m_1,\dots,m_k\), every route has at least \(\sum_i(m_i-1)-(\max_i m_i-1)\) rises.",
"../proofs/paper3.html#thm:edge")

sec("copies","Copies sharpen. They do not distinguish","copies",
["Imagine a thousand observers standing on the same spot with the same instrument. If two states of the world look identical from that spot, a thousand readings will not tell them apart. Nor will a million.",
 "Add one observer standing somewhere else and the two states may separate at once. In the worked example in the paper, any number of copies at one site can name the hidden state at best half the time. Two sites manage 81 per cent after a single reading each.",
 "A thousand copies of a map are not a thousand territories."],
[("Education","A class needs children who see differently, not thirty copies of the same view. Difference is an instrument."),
 ("AI safety and agents","Very many copies of one model share one standpoint. They can fail in the same way at the same time, and adding more does not help."),
 ("Knowing","Evidence gathered from one standpoint cannot settle a question that the standpoint cannot pose."),
 ("Being","A standpoint is a place in the world. Knowledge without one does not exist in these models.")],
r"Say that an instrument cannot tell \(\theta\) from \(\theta'\) when \(p(o\mid\theta)=p(o\mid\theta')\) for every reading \(o\). If none of the instruments of a group can tell \(\theta\) from \(\theta'\), then after any number of readings by any number of members the posterior odds of \(\theta\) against \(\theta'\) are the prior odds. Two groups together can tell them apart as soon as an instrument of either can.",
"../proofs/paper3.html#prop:standpoint")

sec("speed","A loop that outruns its readings","speed",
["A learner follows a moving world through noisy readings. Between readings it also revises itself, and each revision adds a little drift of its own.",
 "Slide the dial to let it revise itself more often between each look at the world. Its error climbs. The weight it gives to its own past falls towards nothing, since its past is no longer worth trusting. To hold its error steady it would need many more readings.",
 "Thinking faster than you look does not make you know more. It makes you forget faster."],
[("Education","Rehearsal without fresh experience drifts. Hands-on contact is not a nice extra. In this model it is required."),
 ("AI safety and agents","A system that improves itself faster than it checks the world loses the world. That gives one exact reason for pacing self-improvement."),
 ("Knowing","No amount of internal computation adds knowledge of the world beyond what the readings carry."),
 ("Being","A mind is kept in the world by contact, not by its own activity.")],
r"Let the world follow \(x_t=x_{t-1}+\omega_t\) with variance \(Q\), observed once in each period with noise of variance \(R\). No state computed from the readings and from independent randomness gives a better estimate than the readings do. If a tracker revises its estimate \(s\) times between readings, each revision adding an independent error of variance \(\sigma^2\), its error is that of a tracker following a world with \(Q\) replaced by \(Q+s\sigma^2\). With no readings the error is unbounded.",
"../proofs/paper3.html#prop:speed")

sec("good-enough","Good-enough adaptation","band",
["A tutor decides how much of the world to show a learner. Show nothing but the learner's own expectation and the learner is perfectly mirrored, and learns nothing. Show everything at once and the surprise is more than the learner can bear.",
 "Between the two is a band. The best course starts by adapting almost completely and then fails the learner a little more at each step, as the learner becomes able to take it. Winnicott called this good-enough adaptation.",
 "There is a threshold. Slide the tolerance below it and the learner never reaches the band, and settles short of what it could have known. Above it, the learner gets all the way."],
[("Education","Graduated failure is not a kindness added to teaching. It is the shape of the best path, and a learner who can bear no surprise is stuck."),
 ("AI safety and agents","Training that never lets a system be wrong and training that overwhelms it both fail, for reasons that can be stated exactly."),
 ("Knowing","There is a least amount of surprise without which the world cannot be followed at all."),
 ("Being","Being met perfectly and being met not at all come to the same thing. Growth needs a near miss.")],
r"A tutor shows \(y=\hat x+\varepsilon\,(x+v-\hat x)\). The learner tolerates a root mean square surprise of at most \(\tau\). At error \(P\) a failure \(\varepsilon\) is tolerable exactly when \(\varepsilon\le\tau/\sqrt{P+Q+R}\), and it allows the best step exactly when \(\varepsilon\ge(P+Q)/(P+Q+R)\). If \(\tau>\sqrt Q\) the best tolerable course reaches the band in finitely many steps, with the failure rising at every step until it does. If \(\tau<\sqrt Q\) a learner who starts outside the band never enters it.",
"../proofs/pedagogy.html#t5",
"This is a model of adaptation between a carer and a child. It is not a model of what Winnicott called potential space, which is about play and creative living. Nothing on this page models where the new comes from.")

sec("time","Time needs memory and contact","arrow",
["Film a learner following its world, then run the film backwards. Can you tell which way is forwards?",
 "If the learner takes nothing from the world, you cannot. If the learner keeps nothing of its own past and is simply overwritten by each new reading, you cannot either. Only a learner that both remembers and meets something has a direction in time.",
 "For the learner that learns best, the size of the arrow is the weight on what is new multiplied by the weight on what is kept. It is greatest when the two are equal. The same shape appears in the sorting line, and half of it is true of any learner at all."],
[("Education","Learning that is all repetition and learning that is all novelty are alike in one respect. Neither has a story."),
 ("AI safety and agents","A system that only consults itself and a system that only reacts are both timeless. An agent with a history needs retained memory and fresh contact together."),
 ("Knowing","The past is partly kept in where a learner now stands, and only if it has been somewhere."),
 ("Being","In these models the direction of time is not a property of a self or of a world. It belongs to their relation.")],
r"Let a learner \(L_t=f(L_{t-1},X_t,\xi_t)\) follow a steady world \(X_t\) that is the same in law backwards and that it does not affect, with noise and starting value independent of the world. Then the film \((X_t,L_t)\) is the same backwards if \(f\) does not depend on \(L_{t-1}\). If \(f\) does not depend on \(X_t\), it is the same backwards exactly when the learner's own steady process is. For a tracker with gain \(g\) the arrow is \[\sigma(g)=\frac QR\cdot\frac{(1-g)^2}{g}\quad(0<g<2),\] which is zero only at \(g=1\), and \(\sigma(0)=0\). At the best gain \(K\) it equals \(K(1-K)\le\tfrac14\).",
"../proofs/arrow.html#t5",
"That memory and contact together are enough for an arrow is shown by exact calculation in two models. It is not proved in general.")

sec("open-box","The open box","openbox",
["So far the marbles were all in the box before the journey began. Now leave the lid off. At any moment something new may arrive, anywhere in the line.",
 "Three things change. The past becomes a finite, settled thing, since a line of five has had exactly five arrivals. The future becomes unbounded, since nothing is ever finished, not even a line in perfect order. The neat symmetry between past and future, which the closed box had, is gone. It was made by closing the lid.",
 "Watch the count of possible pasts. A line in complete disorder has one. As the line tidies itself the count climbs, and order turns out to be the place where the most histories meet and can no longer be told apart."],
[("Education","Meet a learner near where they are. Something new that lands far from where it belongs costs its distance, and something that lands in its place costs nothing."),
 ("AI safety and agents","One surprise shows that a system's map was incomplete. No amount of watching can show that it is complete."),
 ("Knowing","Openness can be shown. Closure cannot."),
 ("Being","A model can say what follows if the world is open. It cannot say that the world is open, and every attempt to model openness closes it again one level up.")],
r"Let a step be a move or an arrival of a new item at any place with any rank. Every past of a line of length \(m\) has exactly \(m\) arrivals and at most \(m(m-1)/2-E\) moves, so its pasts are finite in number. Every line has a step open to it. There is no map of the lines to themselves that turns every step round. Every move strictly increases the number of pasts, and the reversed line has exactly one. An arrival into a line in order, with \(p\) items to its left and \(r\) items smaller, creates exactly \(|p-r|\) pairs out of order.",
"../proofs/arrow.html#t6")

sec("ruler-yields","When the ruler gives way","yield",
["In everything above the ruler stayed fixed and the line did all the adjusting. Let the ruler adjust as well. When two neighbours disagree with it, either they change places, or the ruler changes its mind about those two.",
 "Step through the small example. The ruler gives way once. That concession turns two other marbles into a disagreement that was not there before. The line gives way in turn. They end agreed, on an order that neither began with and that does not lie between them.",
 "Giving way costs no time and saves none. A ruler can give way on one point alone only when the two marbles are next to each other in its ranking. Otherwise one change of verdict carries others with it."],
[("Education","When teacher and learner both adjust, they can arrive somewhere neither had in mind. That is not a failure of the plan."),
 ("AI safety and agents","An objective that can be revised by the system it measures will end in agreement with it. Agreement alone tells you nothing about where they ended."),
 ("Knowing","The Mole can change the Eagle. A ruler is not above the thing it measures."),
 ("Being","The outcome is made with both. Even so, every outcome here was among the orders listed beforehand, so this is adjustment and not creation.")],
r"Let a ruler be a ranking of the items. At a neighbouring pair that is out of order, either the two items change places or they exchange ranks. Every run has exactly \(E(p)\) steps and ends with the line in order by the final ruler. Every line between \(p\) and the first ruler's aim is a possible ending, and an ending need not lie between. When two items whose ranks differ by \(g\) exchange ranks, the ruler changes its verdict on exactly \(2g-1\) pairs.",
"../proofs/rulers.html#r4")

head='''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Eagle and the Mole, explained &middot; Potential Space</title>
<meta name="description" content="A plain explainer of what has been proved in a line of numbered marbles, and what it may mean for education, AI, knowing and being.">
<link rel="stylesheet" href="../style.css">
<link rel="stylesheet" href="explainer.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
</head>
<body>
<main class="wide">
  <header>
    <p class="kicker"><a href="../">potentialspace.ai</a></p>
    <h1>The Eagle and the Mole</h1>
    <p class="lede">What a line of marbles can prove about learning, knowing and time.</p>
    <p class="by">Alexander Sabine</p>
  </header>

  <section>
    <h2>Start here</h2>
    <p>Everything on this page comes from one small machine. A line of numbered marbles sorts itself, one exchange of neighbours at a time. Nobody is in charge of it. It is simple enough that things can be <em>proved</em> about it, for lines of any length, and then checked by computer.</p>
    <p>The <b>Eagle</b> and the <b>Mole</b> are two ways of measuring the same line. The Eagle sees the whole from above. The Mole sees only its neighbours. They are not characters and they do not act. They are rulers, and the heart of this work is that the two rulers tell different true stories about one journey.</p>
    <p>Each part below has a moving picture, a plain account, and what I think it means in four areas. The exact statement sits in a fold underneath, with a link to its proof. Every proof listed has been written out in full, checked by computer on small cases, and read by an independent reader.</p>
    <p class="note">One caution, once, for the whole page. The results are exact for marbles and for a very simple model of a learner. What they mean for children, for AI and for anything larger is my reading. I have tried to mark where the proof stops.</p>
  </section>

  <section>
    <h2>Why this matters for 2027</h2>
    <p>By 2027 a great deal of thinking will be done by AI systems that are copies of a few models, that pool what they find, and that may revise themselves faster than they can check the world. A pooled view is an Eagle's view. It is smooth and sure, and it has forgotten how anyone got there.</p>
    <p>That is the moment at which the difference between the two rulers stops being a curiosity. What does a pooled view erase? What does a learner on the ground know that the view from above does not? Can a system that works on itself keep hold of the world? These have exact answers in the small machine, and the answers are a place to start.</p>
  </section>

  <nav class="toc" aria-label="Parts of this page"><h2>The parts</h2><ol>
'''
toc="".join(f'    <li><a href="#{s["id"]}">{s["title"]}</a></li>\n' for s in S)
body=""
for n,s in enumerate(S,1):
    body+=f'''
  <section class="part" id="{s["id"]}">
    <p class="num">{n:02d}</p>
    <h2 class="title">{s["title"]}</h2>
    <figure class="demo" data-demo="{s["demo"]}" aria-label="A moving picture for this part. Its content is described in the text beside it."></figure>
'''
    for p in s["body"]: body+=f'    <p>{p}</p>\n'
    body+='    <dl class="means">\n'+"".join(f'      <div><dt>{a}</dt><dd>{b}</dd></div>\n' for a,b in s["means"])+'    </dl>\n'
    if s["caveat"]: body+=f'    <p class="note">{s["caveat"]}</p>\n'
    body+=f'''    <details class="lemma">
      <summary>The lemma, as proved in a number array</summary>
      <p>{s["lemma"]}</p>
      <p class="status"><span>Proof written</span><span>Checked by computer</span><span>Read independently</span><a href="{s["link"]}">Read the proof</a></p>
    </details>
  </section>
'''
tail='''
  <section>
    <h2>What is not claimed</h2>
    <p>Nothing here says where anything new comes from. In every model on this page the possibilities were listed before the journey began, even in the open box, since I wrote the rule for what may arrive.</p>
    <p>Nothing here proves a view about the real world. The proofs concern marbles and a simple learner. They show what follows from stated rules, and they mark quite precisely where they stop.</p>
    <p>Nothing here settles what any of this means for a child. For that you need children.</p>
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
print(len(S),"parts")
