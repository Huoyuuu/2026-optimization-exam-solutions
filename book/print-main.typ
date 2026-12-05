#import "/book/lib.typ": *
#show: conf.with(compact: true, course: [最优化方法#h(0.6em)往年试题参考解析])
#show heading.where(level: 2): it => { pred-counter.update(0); it }

#include "/book/front.typ"
#include "/book/parts/01-calc.typ"
#include "/book/parts/02-convex.typ"
#include "/book/parts/03-lp.typ"
#include "/book/parts/04-newton.typ"
#include "/book/parts/05-cg.typ"
#include "/book/parts/06-qn.typ"
#include "/book/parts/07-hj.typ"
#include "/book/parts/08-lsq.typ"
#include "/book/parts/09-kkt.typ"
#include "/book/parts/10-zout.typ"
#include "/book/parts/11-penalty.typ"
