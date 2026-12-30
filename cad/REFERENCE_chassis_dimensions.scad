// Reference chassis dimensions, mm
$fn=64;
W=138.0; L=215.0; T=5.0;
module capslot(len=14,w=4.2){hull(){translate([-(len-w)/2,0])circle(d=w);translate([(len-w)/2,0])circle(d=w);}}
module rr(w,l,r){offset(r=r)square([w-2*r,l-2*r],center=true);}
linear_extrude(T) difference(){
 rr(W,L,8);
 for(s=[-1,1],x=[32,57],y=[-92.5,-67.5])translate([s*x,y])capslot();
 for(x=[-40,40],y=[-39,-3])translate([x,y])circle(d=3.6);
 for(x=[-23,23],y=[21,71])translate([x,y])circle(d=3.6);
 translate([0,91])circle(d=6.6);
}
