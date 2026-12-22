(()=>{var jh=0,xc=1,eu=2;var Pr=1,Mo=2,Ss=3,yi=0,jt=1,ln=2,si=0,vi=1,Xn=2,_c=3,yc=4,tu=5;var ki=100,nu=101,iu=102,su=103,ru=104,au=200,ou=201,lu=202,cu=203,vc=204,Mc=205,hu=206,uu=207,du=208,fu=209,pu=210,mu=211,gu=212,xu=213,_u=214,Oa=0,Fa=1,Ba=2,hs=3,Ha=4,za=5,ka=6,Ga=7,Sc=0,yu=1,vu=2,Yn=0,Ir=1,Lr=2,Nr=3,Gi=4,Dr=5,Ur=6,Or=7;var bc=300,ri=301,Mi=302,Vi=303,Fr=304,Jt=1e3,dn=1001,Va=1002,kt=1003,So=1004;var Ec=1005;var Qt=1006,Mu=1007;var ai=1008;var cn=1009,Tc=1010,wc=1011,bs=1012,bo=1013,Cn=1014,mn=1015,qt=1016,Eo=1017,To=1018,Wi=1020,Ac=35902,Rc=35899,Cc=1021,Pc=1022,Pn=1023,Hn=1026,qn=1027,wo=1028,Ao=1029,Si=1030,Ro=1031;var Co=1033,Br=33776,Hr=33777,zr=33778,kr=33779,Po=35840,Io=35841,Lo=35842,No=35843,Do=36196,Uo=37492,Oo=37496,Fo=37488,Bo=37489,Gr=37490,Ho=37491,zo=37808,ko=37809,Go=37810,Vo=37811,Wo=37812,Xo=37813,Yo=37814,qo=37815,$o=37816,Zo=37817,Ko=37818,Jo=37819,Qo=37820,jo=37821,el=36492,tl=36494,nl=36495,il=36283,sl=36284,Vr=36285,rl=36286;var Zs=2300,Wa=2301,Da=2302,rc=2303,ac=2400,oc=2401,lc=2402;var Su=3200;var al=0,bu=1,oi="",yt="srgb",Ks="srgb-linear",Js="linear",wt="srgb";var Ua=7680;var Eu=519,Tu=512,wu=513,Au=514,Ic=515,Ru=516,Cu=517,Lc=518,Nc=519,Pu=35044,Dc=35048;var Uc="300 es",_n=2e3,us=2001;function O0(i){for(let e=i.length-1;e>=0;--e)if(i[e]>=65535)return!0;return!1}var F0={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(F0.Float16Array=Float16Array);function B0(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}function Qs(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function Iu(){let i=Qs("canvas");return i.style.display="block",i}var dh={},ds=null;function Oc(...i){let e="THREE."+i.shift();ds?ds("log",e,...i):console.log(e,...i)}function Lu(i){let e=i[0];if(typeof e=="string"&&e.startsWith("TSL:")){let t=i[1];t&&t.isStackTrace?i[0]+=" "+t.getLocation():i[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return i}function Je(...i){i=Lu(i);let e="THREE."+i.shift();if(ds)ds("warn",e,...i);else{let t=i[0];t&&t.isStackTrace?console.warn(t.getError(e)):console.warn(e,...i)}}function et(...i){i=Lu(i);let e="THREE."+i.shift();if(ds)ds("error",e,...i);else{let t=i[0];t&&t.isStackTrace?console.error(t.getError(e)):console.error(e,...i)}}function yn(...i){let e=i.join(" ");e in dh||(dh[e]=!0,Je(...i))}function Nu(i,e,t){return new Promise(function(n,s){function r(){switch(i.clientWaitSync(e,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:s();break;case i.TIMEOUT_EXPIRED:setTimeout(r,t);break;default:n()}}setTimeout(r,t)})}var Du={[Oa]:Oa,[Ba]:ka,[Ha]:Ha,[hs]:za,[Fa]:Fa,[ka]:Ba,[Ga]:Ga,[za]:hs},zn=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[e]===void 0&&(n[e]=[]),n[e].indexOf(t)===-1&&n[e].push(t)}hasEventListener(e,t){let n=this._listeners;return n===void 0?!1:n[e]!==void 0&&n[e].indexOf(t)!==-1}removeEventListener(e,t){let n=this._listeners;if(n===void 0)return;let s=n[e];if(s!==void 0){let r=s.indexOf(t);r!==-1&&s.splice(r,1)}}dispatchEvent(e){let t=this._listeners;if(t===void 0)return;let n=t[e.type];if(n!==void 0){e.target=this;let s=n.slice(0);for(let r=0,a=s.length;r<a;r++)s[r].call(this,e);e.target=null}}},en=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"];var Il=Math.PI/180,Xa=180/Math.PI;function Es(){let i=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(en[i&255]+en[i>>8&255]+en[i>>16&255]+en[i>>24&255]+"-"+en[e&255]+en[e>>8&255]+"-"+en[e>>16&15|64]+en[e>>24&255]+"-"+en[t&63|128]+en[t>>8&255]+"-"+en[t>>16&255]+en[t>>24&255]+en[n&255]+en[n>>8&255]+en[n>>16&255]+en[n>>24&255]).toLowerCase()}function mt(i,e,t){return Math.max(e,Math.min(t,i))}function H0(i,e){return(i%e+e)%e}function Ll(i,e,t){return(1-t)*i+t*e}function ol(i){return Math.pow(2,Math.floor(Math.log2(i)))}function Fc(i){switch(i.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function z0(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=Fc(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(i/t,-1)}function k0(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=Fc(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(i*t)}var Ee=class{static{this.prototype.isVector2=!0}constructor(e=0,t=0){this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("THREE.Vector2: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,n=this.y,s=e.elements;return this.x=s[0]*t+s[3]*n+s[6],this.y=s[1]*t+s[4]*n+s[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=mt(this.x,e.x,t.x),this.y=mt(this.y,e.y,t.y),this}clampScalar(e,t){return this.x=mt(this.x,e,t),this.y=mt(this.y,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(mt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(mt(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y;return t*t+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let n=Math.cos(t),s=Math.sin(t),r=this.x-e.x,a=this.y-e.y;return this.x=r*n-a*s+e.x,this.y=r*s+a*n+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},vn=class{constructor(e=0,t=0,n=0,s=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=n,this._w=s}static slerpFlat(e,t,n,s,r,a,o){let l=n[s+0],c=n[s+1],h=n[s+2],d=n[s+3],u=r[a+0],f=r[a+1],m=r[a+2],_=r[a+3];if(d!==_||l!==u||c!==f||h!==m){let p=l*u+c*f+h*m+d*_;p<0&&(u=-u,f=-f,m=-m,_=-_,p=-p);let g=1-o;if(p<.9995){let y=Math.acos(p),S=Math.sin(y);g=Math.sin(g*y)/S,o=Math.sin(o*y)/S,l=l*g+u*o,c=c*g+f*o,h=h*g+m*o,d=d*g+_*o}else{l=l*g+u*o,c=c*g+f*o,h=h*g+m*o,d=d*g+_*o;let y=1/Math.sqrt(l*l+c*c+h*h+d*d);l*=y,c*=y,h*=y,d*=y}}e[t]=l,e[t+1]=c,e[t+2]=h,e[t+3]=d}static multiplyQuaternionsFlat(e,t,n,s,r,a){let o=n[s],l=n[s+1],c=n[s+2],h=n[s+3],d=r[a],u=r[a+1],f=r[a+2],m=r[a+3];return e[t]=o*m+h*d+l*f-c*u,e[t+1]=l*m+h*u+c*d-o*f,e[t+2]=c*m+h*f+o*u-l*d,e[t+3]=h*m-o*d-l*u-c*f,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,n,s){return this._x=e,this._y=t,this._z=n,this._w=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let n=e._x,s=e._y,r=e._z,a=e._order,o=Math.cos,l=Math.sin,c=o(n/2),h=o(s/2),d=o(r/2),u=l(n/2),f=l(s/2),m=l(r/2);switch(a){case"XYZ":this._x=u*h*d+c*f*m,this._y=c*f*d-u*h*m,this._z=c*h*m+u*f*d,this._w=c*h*d-u*f*m;break;case"YXZ":this._x=u*h*d+c*f*m,this._y=c*f*d-u*h*m,this._z=c*h*m-u*f*d,this._w=c*h*d+u*f*m;break;case"ZXY":this._x=u*h*d-c*f*m,this._y=c*f*d+u*h*m,this._z=c*h*m+u*f*d,this._w=c*h*d-u*f*m;break;case"ZYX":this._x=u*h*d-c*f*m,this._y=c*f*d+u*h*m,this._z=c*h*m-u*f*d,this._w=c*h*d+u*f*m;break;case"YZX":this._x=u*h*d+c*f*m,this._y=c*f*d+u*h*m,this._z=c*h*m-u*f*d,this._w=c*h*d-u*f*m;break;case"XZY":this._x=u*h*d-c*f*m,this._y=c*f*d-u*h*m,this._z=c*h*m+u*f*d,this._w=c*h*d+u*f*m;break;default:Je("Quaternion: .setFromEuler() encountered an unknown order: "+a)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let n=t/2,s=Math.sin(n);return this._x=e.x*s,this._y=e.y*s,this._z=e.z*s,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,n=t[0],s=t[4],r=t[8],a=t[1],o=t[5],l=t[9],c=t[2],h=t[6],d=t[10],u=n+o+d;if(u>0){let f=.5/Math.sqrt(u+1);this._w=.25/f,this._x=(h-l)*f,this._y=(r-c)*f,this._z=(a-s)*f}else if(n>o&&n>d){let f=2*Math.sqrt(1+n-o-d);this._w=(h-l)/f,this._x=.25*f,this._y=(s+a)/f,this._z=(r+c)/f}else if(o>d){let f=2*Math.sqrt(1+o-n-d);this._w=(r-c)/f,this._x=(s+a)/f,this._y=.25*f,this._z=(l+h)/f}else{let f=2*Math.sqrt(1+d-n-o);this._w=(a-s)/f,this._x=(r+c)/f,this._y=(l+h)/f,this._z=.25*f}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let n=e.dot(t)+1;return n<1e-8?(n=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=n):(this._x=0,this._y=-e.z,this._z=e.y,this._w=n)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=n),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(mt(this.dot(e),-1,1)))}rotateTowards(e,t){let n=this.angleTo(e);if(n===0)return this;let s=Math.min(1,t/n);return this.slerp(e,s),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let n=e._x,s=e._y,r=e._z,a=e._w,o=t._x,l=t._y,c=t._z,h=t._w;return this._x=n*h+a*o+s*c-r*l,this._y=s*h+a*l+r*o-n*c,this._z=r*h+a*c+n*l-s*o,this._w=a*h-n*o-s*l-r*c,this._onChangeCallback(),this}slerp(e,t){let n=e._x,s=e._y,r=e._z,a=e._w,o=this.dot(e);o<0&&(n=-n,s=-s,r=-r,a=-a,o=-o);let l=1-t;if(o<.9995){let c=Math.acos(o),h=Math.sin(c);l=Math.sin(l*c)/h,t=Math.sin(t*c)/h,this._x=this._x*l+n*t,this._y=this._y*l+s*t,this._z=this._z*l+r*t,this._w=this._w*l+a*t,this._onChangeCallback()}else this._x=this._x*l+n*t,this._y=this._y*l+s*t,this._z=this._z*l+r*t,this._w=this._w*l+a*t,this.normalize();return this}slerpQuaternions(e,t,n){return this.copy(e).slerp(t,n)}random(){let e=2*Math.PI*Math.random(),t=2*Math.PI*Math.random(),n=Math.random(),s=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(s*Math.sin(e),s*Math.cos(e),r*Math.sin(t),r*Math.cos(t))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},O=class{static{this.prototype.isVector3=!0}constructor(e=0,t=0,n=0){this.x=e,this.y=t,this.z=n}set(e,t,n){return n===void 0&&(n=this.z),this.x=e,this.y=t,this.z=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("THREE.Vector3: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(fh.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(fh.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,n=this.y,s=this.z,r=e.elements;return this.x=r[0]*t+r[3]*n+r[6]*s,this.y=r[1]*t+r[4]*n+r[7]*s,this.z=r[2]*t+r[5]*n+r[8]*s,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,n=this.y,s=this.z,r=e.elements,a=1/(r[3]*t+r[7]*n+r[11]*s+r[15]);return this.x=(r[0]*t+r[4]*n+r[8]*s+r[12])*a,this.y=(r[1]*t+r[5]*n+r[9]*s+r[13])*a,this.z=(r[2]*t+r[6]*n+r[10]*s+r[14])*a,this}applyQuaternion(e){let t=this.x,n=this.y,s=this.z,r=e.x,a=e.y,o=e.z,l=e.w,c=2*(a*s-o*n),h=2*(o*t-r*s),d=2*(r*n-a*t);return this.x=t+l*c+a*d-o*h,this.y=n+l*h+o*c-r*d,this.z=s+l*d+r*h-a*c,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,n=this.y,s=this.z,r=e.elements;return this.x=r[0]*t+r[4]*n+r[8]*s,this.y=r[1]*t+r[5]*n+r[9]*s,this.z=r[2]*t+r[6]*n+r[10]*s,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=mt(this.x,e.x,t.x),this.y=mt(this.y,e.y,t.y),this.z=mt(this.z,e.z,t.z),this}clampScalar(e,t){return this.x=mt(this.x,e,t),this.y=mt(this.y,e,t),this.z=mt(this.z,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(mt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let n=e.x,s=e.y,r=e.z,a=t.x,o=t.y,l=t.z;return this.x=s*l-r*o,this.y=r*a-n*l,this.z=n*o-s*a,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let n=e.dot(this)/t;return this.copy(e).multiplyScalar(n)}projectOnPlane(e){return Nl.copy(this).projectOnVector(e),this.sub(Nl)}reflect(e){return this.sub(Nl.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(mt(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y,s=this.z-e.z;return t*t+n*n+s*s}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,n){let s=Math.sin(t)*e;return this.x=s*Math.sin(n),this.y=Math.cos(t)*e,this.z=s*Math.cos(n),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,n){return this.x=e*Math.sin(t),this.y=n,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),n=this.setFromMatrixColumn(e,1).length(),s=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=n,this.z=s,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=Math.random()*Math.PI*2,t=Math.random()*2-1,n=Math.sqrt(1-t*t);return this.x=n*Math.cos(e),this.y=t,this.z=n*Math.sin(e),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Nl=new O,fh=new vn,rt=class{static{this.prototype.isMatrix3=!0}constructor(e,t,n,s,r,a,o,l,c){this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,n,s,r,a,o,l,c)}set(e,t,n,s,r,a,o,l,c){let h=this.elements;return h[0]=e,h[1]=s,h[2]=o,h[3]=t,h[4]=r,h[5]=l,h[6]=n,h[7]=a,h[8]=c,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],this}extractBasis(e,t,n){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,s=t.elements,r=this.elements,a=n[0],o=n[3],l=n[6],c=n[1],h=n[4],d=n[7],u=n[2],f=n[5],m=n[8],_=s[0],p=s[3],g=s[6],y=s[1],S=s[4],v=s[7],w=s[2],T=s[5],x=s[8];return r[0]=a*_+o*y+l*w,r[3]=a*p+o*S+l*T,r[6]=a*g+o*v+l*x,r[1]=c*_+h*y+d*w,r[4]=c*p+h*S+d*T,r[7]=c*g+h*v+d*x,r[2]=u*_+f*y+m*w,r[5]=u*p+f*S+m*T,r[8]=u*g+f*v+m*x,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],a=e[4],o=e[5],l=e[6],c=e[7],h=e[8];return t*a*h-t*o*c-n*r*h+n*o*l+s*r*c-s*a*l}invert(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],a=e[4],o=e[5],l=e[6],c=e[7],h=e[8],d=h*a-o*c,u=o*l-h*r,f=c*r-a*l,m=t*d+n*u+s*f;if(m===0)return this.set(0,0,0,0,0,0,0,0,0);let _=1/m;return e[0]=d*_,e[1]=(s*c-h*n)*_,e[2]=(o*n-s*a)*_,e[3]=u*_,e[4]=(h*t-s*l)*_,e[5]=(s*r-o*t)*_,e[6]=f*_,e[7]=(n*l-c*t)*_,e[8]=(a*t-n*r)*_,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,n,s,r,a,o){let l=Math.cos(r),c=Math.sin(r);return this.set(n*l,n*c,-n*(l*a+c*o)+a+e,-s*c,s*l,-s*(-c*a+l*o)+o+t,0,0,1),this}scale(e,t){return yn("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(Dl.makeScale(e,t)),this}rotate(e){return yn("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(Dl.makeRotation(-e)),this}translate(e,t){return yn("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(Dl.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,n,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,n=e.elements;for(let s=0;s<9;s++)if(t[s]!==n[s])return!1;return!0}fromArray(e,t=0){for(let n=0;n<9;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e}clone(){return new this.constructor().fromArray(this.elements)}},Dl=new rt,ph=new rt().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),mh=new rt().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function G0(){let i={enabled:!0,workingColorSpace:Ks,spaces:{},convert:function(s,r,a){return this.enabled===!1||r===a||!r||!a||(this.spaces[r].transfer===wt&&(s.r=ti(s.r),s.g=ti(s.g),s.b=ti(s.b)),this.spaces[r].primaries!==this.spaces[a].primaries&&(s.applyMatrix3(this.spaces[r].toXYZ),s.applyMatrix3(this.spaces[a].fromXYZ)),this.spaces[a].transfer===wt&&(s.r=cs(s.r),s.g=cs(s.g),s.b=cs(s.b))),s},workingToColorSpace:function(s,r){return this.convert(s,this.workingColorSpace,r)},colorSpaceToWorking:function(s,r){return this.convert(s,r,this.workingColorSpace)},getPrimaries:function(s){return this.spaces[s].primaries},getTransfer:function(s){return s===oi?Js:this.spaces[s].transfer},getToneMappingMode:function(s){return this.spaces[s].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(s,r=this.workingColorSpace){return s.fromArray(this.spaces[r].luminanceCoefficients)},define:function(s){Object.assign(this.spaces,s)},_getMatrix:function(s,r,a){return s.copy(this.spaces[a].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(s){return this.spaces[s].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(s=this.workingColorSpace){return this.spaces[s].workingColorSpaceConfig.unpackColorSpace}},e=[.64,.33,.3,.6,.15,.06],t=[.2126,.7152,.0722],n=[.3127,.329];return i.define({[Ks]:{primaries:e,whitePoint:n,transfer:Js,toXYZ:ph,fromXYZ:mh,luminanceCoefficients:t,workingColorSpaceConfig:{unpackColorSpace:yt},outputColorSpaceConfig:{drawingBufferColorSpace:yt}},[yt]:{primaries:e,whitePoint:n,transfer:wt,toXYZ:ph,fromXYZ:mh,luminanceCoefficients:t,outputColorSpaceConfig:{drawingBufferColorSpace:yt}}}),i}var _t=G0();function ti(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function cs(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var Zi,Ya=class{static getDataURL(e,t="image/png"){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let n;if(e instanceof HTMLCanvasElement)n=e;else{Zi===void 0&&(Zi=Qs("canvas")),Zi.width=e.width,Zi.height=e.height;let s=Zi.getContext("2d");e instanceof ImageData?s.putImageData(e,0,0):s.drawImage(e,0,0,e.width,e.height),n=Zi}return n.toDataURL(t)}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=Qs("canvas");t.width=e.width,t.height=e.height;let n=t.getContext("2d");n.drawImage(e,0,0,e.width,e.height);let s=n.getImageData(0,0,e.width,e.height),r=s.data;for(let a=0;a<r.length;a++)r[a]=ti(r[a]/255)*255;return n.putImageData(s,0,0),t}else if(e.data){let t=e.data.slice(0);for(let n=0;n<t.length;n++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[n]=Math.floor(ti(t[n]/255)*255):t[n]=ti(t[n]);return{data:t,width:e.width,height:e.height}}else return Je("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},V0=0,fs=class{constructor(e=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:V0++}),this.uuid=Es(),this.data=e,this.dataReady=!0,this.version=0}getSize(e){let t=this.data;return typeof HTMLVideoElement<"u"&&t instanceof HTMLVideoElement?e.set(t.videoWidth,t.videoHeight,0):typeof VideoFrame<"u"&&t instanceof VideoFrame?e.set(t.displayWidth,t.displayHeight,0):t!==null?e.set(t.width||0,t.height||0,t.depth||0):e.set(0,0,0),e}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let n={uuid:this.uuid,url:""},s=this.data;if(s!==null){let r;if(Array.isArray(s)){r=[];for(let a=0,o=s.length;a<o;a++)s[a].isDataTexture?r.push(Ul(s[a].image)):r.push(Ul(s[a]))}else r=Ul(s);n.url=r}return t||(e.images[this.uuid]=n),n}};function Ul(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?Ya.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(Je("Texture: Unable to serialize Texture."),{})}var W0=0,Ol=new O,an=class i extends zn{constructor(e=i.DEFAULT_IMAGE,t=i.DEFAULT_MAPPING,n=dn,s=dn,r=Qt,a=ai,o=Pn,l=cn,c=i.DEFAULT_ANISOTROPY,h=oi){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:W0++}),this.uuid=Es(),this.name="",this.source=new fs(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=n,this.wrapT=s,this.magFilter=r,this.minFilter=a,this.anisotropy=c,this.format=o,this.internalFormat=null,this.type=l,this.offset=new Ee(0,0),this.repeat=new Ee(1,1),this.center=new Ee(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new rt,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=h,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(e&&e.depth&&e.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(Ol).x}get height(){return this.source.getSize(Ol).y}get depth(){return this.source.getSize(Ol).z}get image(){return this.source.data}set image(e){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.normalized=e.normalized,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.mipmapsAutoUpdate=e.mipmapsAutoUpdate,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.renderTarget=e.renderTarget,this.isRenderTargetTexture=e.isRenderTargetTexture,this.isPMREMTexture=e.isPMREMTexture,this.isArrayTexture=e.isArrayTexture,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}setValues(e){for(let t in e){let n=e[t];if(n===void 0){Je(`Texture.setValues(): parameter '${t}' has value of undefined.`);continue}let s=this[t];if(s===void 0){Je(`Texture.setValues(): property '${t}' does not exist.`);continue}s&&n&&s.isVector2&&n.isVector2||s&&n&&s.isVector3&&n.isVector3||s&&n&&s.isMatrix3&&n.isMatrix3?s.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),t||(e.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==bc)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case Jt:e.x=e.x-Math.floor(e.x);break;case dn:e.x=e.x<0?0:1;break;case Va:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case Jt:e.y=e.y-Math.floor(e.y);break;case dn:e.y=e.y<0?0:1;break;case Va:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(e){e===!0&&this.pmremVersion++}};an.DEFAULT_IMAGE=null;an.DEFAULT_MAPPING=bc;an.DEFAULT_ANISOTROPY=1;var Dt=class{static{this.prototype.isVector4=!0}constructor(e=0,t=0,n=0,s=1){this.x=e,this.y=t,this.z=n,this.w=s}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,n,s){return this.x=e,this.y=t,this.z=n,this.w=s,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("THREE.Vector4: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,n=this.y,s=this.z,r=this.w,a=e.elements;return this.x=a[0]*t+a[4]*n+a[8]*s+a[12]*r,this.y=a[1]*t+a[5]*n+a[9]*s+a[13]*r,this.z=a[2]*t+a[6]*n+a[10]*s+a[14]*r,this.w=a[3]*t+a[7]*n+a[11]*s+a[15]*r,this}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this.w/=e.w,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){let t=mt(e.w,-1,1);this.w=2*Math.acos(t);let n=Math.sqrt(1-t*t);return n<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/n,this.y=e.y/n,this.z=e.z/n),this}setAxisAngleFromRotationMatrix(e){let t,n,s,r,l=e.elements,c=l[0],h=l[4],d=l[8],u=l[1],f=l[5],m=l[9],_=l[2],p=l[6],g=l[10];if(Math.abs(h-u)<.01&&Math.abs(d-_)<.01&&Math.abs(m-p)<.01){if(Math.abs(h+u)<.1&&Math.abs(d+_)<.1&&Math.abs(m+p)<.1&&Math.abs(c+f+g-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let S=(c+1)/2,v=(f+1)/2,w=(g+1)/2,T=(h+u)/4,x=(d+_)/4,E=(m+p)/4;return S>v&&S>w?S<.01?(n=0,s=.707106781,r=.707106781):(n=Math.sqrt(S),s=T/n,r=x/n):v>w?v<.01?(n=.707106781,s=0,r=.707106781):(s=Math.sqrt(v),n=T/s,r=E/s):w<.01?(n=.707106781,s=.707106781,r=0):(r=Math.sqrt(w),n=x/r,s=E/r),this.set(n,s,r,t),this}let y=Math.sqrt((p-m)*(p-m)+(d-_)*(d-_)+(u-h)*(u-h));return Math.abs(y)<.001&&(y=1),this.x=(p-m)/y,this.y=(d-_)/y,this.z=(u-h)/y,this.w=Math.acos((c+f+g-1)/2),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this.w=t[15],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=mt(this.x,e.x,t.x),this.y=mt(this.y,e.y,t.y),this.z=mt(this.z,e.z,t.z),this.w=mt(this.w,e.w,t.w),this}clampScalar(e,t){return this.x=mt(this.x,e,t),this.y=mt(this.y,e,t),this.z=mt(this.z,e,t),this.w=mt(this.w,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(mt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this.w=e.w+(t.w-e.w)*n,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},qa=class extends zn{constructor(e=1,t=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Qt,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=n.depth,this.scissor=new Dt(0,0,e,t),this.scissorTest=!1,this.viewport=new Dt(0,0,e,t),this.textures=[];let s=n.count;for(let r=0;r<s;r++)this.textures[r]=new an({width:e,height:t,depth:n.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(e={}){let t={minFilter:Qt,generateMipmaps:!1,flipY:!1,internalFormat:null};e.mapping!==void 0&&(t.mapping=e.mapping),e.wrapS!==void 0&&(t.wrapS=e.wrapS),e.wrapT!==void 0&&(t.wrapT=e.wrapT),e.wrapR!==void 0&&(t.wrapR=e.wrapR),e.magFilter!==void 0&&(t.magFilter=e.magFilter),e.minFilter!==void 0&&(t.minFilter=e.minFilter),e.format!==void 0&&(t.format=e.format),e.type!==void 0&&(t.type=e.type),e.anisotropy!==void 0&&(t.anisotropy=e.anisotropy),e.colorSpace!==void 0&&(t.colorSpace=e.colorSpace),e.flipY!==void 0&&(t.flipY=e.flipY),e.generateMipmaps!==void 0&&(t.generateMipmaps=e.generateMipmaps),e.mipmapsAutoUpdate!==void 0&&(t.mipmapsAutoUpdate=e.mipmapsAutoUpdate),e.internalFormat!==void 0&&(t.internalFormat=e.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(t)}get texture(){return this.textures[0]}set texture(e){this.textures[0]=e}set depthTexture(e){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),e!==null&&e.renderTarget===null&&(e.renderTarget=this),this._depthTexture=e}get depthTexture(){return this._depthTexture}setSize(e,t,n=1){if(this.width!==e||this.height!==t||this.depth!==n){this.width=e,this.height=t,this.depth=n;for(let r=0,a=this.textures.length;r<a;r++){let o=this.textures[r],l=o.images?o.images[0]:o.image;l.width=e,l.height=t,l.depth=n,o.isData3DTexture!==!0&&(o.isArrayTexture=l.depth>1)}let s=this._depthTexture;this.textures.length===0&&s!==null&&s.renderTarget===this&&(s.image.width=e,s.image.height=t,s.image.depth=n),this.dispose()}this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.textures.length=0;for(let t=0,n=e.textures.length;t<n;t++){this.textures[t]=e.textures[t].clone(),this.textures[t].isRenderTargetTexture=!0,this.textures[t].renderTarget=this;let s=Object.assign({},e.textures[t].image);this.textures[t].source=new fs(s)}if(this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,this.resolveColorBuffer=e.resolveColorBuffer,this.resolveDepthBuffer=e.resolveDepthBuffer,this.resolveStencilBuffer=e.resolveStencilBuffer,this.storeMultisampledColorBuffer=e.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=e.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=e.storeMultisampledStencilBuffer,e.depthTexture!==null)if(e.depthTexture.renderTarget===e){let t=e.depthTexture.clone();t.renderTarget=null,this.depthTexture=t}else this.depthTexture=e.depthTexture;else this.depthTexture=null;return this.samples=e.samples,this.multiview=e.multiview,this.useArrayDepthTexture=e.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},Gt=class extends qa{constructor(e=1,t=1,n={}){super(e,t,n),this.isWebGLRenderTarget=!0}},js=class extends an{constructor(e=null,t=1,n=1,s=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:n,depth:s},this.magFilter=kt,this.minFilter=kt,this.wrapR=dn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}addLayerUpdate(e){this.layerUpdates.add(e)}clearLayerUpdates(){this.layerUpdates.clear()}};var $a=class extends an{constructor(e=null,t=1,n=1,s=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:n,depth:s},this.magFilter=kt,this.minFilter=kt,this.wrapR=dn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}};var At=class i{static{this.prototype.isMatrix4=!0}constructor(e,t,n,s,r,a,o,l,c,h,d,u,f,m,_,p){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,n,s,r,a,o,l,c,h,d,u,f,m,_,p)}set(e,t,n,s,r,a,o,l,c,h,d,u,f,m,_,p){let g=this.elements;return g[0]=e,g[4]=t,g[8]=n,g[12]=s,g[1]=r,g[5]=a,g[9]=o,g[13]=l,g[2]=c,g[6]=h,g[10]=d,g[14]=u,g[3]=f,g[7]=m,g[11]=_,g[15]=p,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],t[9]=n[9],t[10]=n[10],t[11]=n[11],t[12]=n[12],t[13]=n[13],t[14]=n[14],t[15]=n[15],this}copyPosition(e){let t=this.elements,n=e.elements;return t[12]=n[12],t[13]=n[13],t[14]=n[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,n){return this.determinantAffine()===0?(e.set(1,0,0),t.set(0,1,0),n.set(0,0,1),this):(e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(e,t,n){return this.set(e.x,t.x,n.x,0,e.y,t.y,n.y,0,e.z,t.z,n.z,0,0,0,0,1),this}extractRotation(e){if(e.determinantAffine()===0)return this.identity();let t=this.elements,n=e.elements,s=1/Ki.setFromMatrixColumn(e,0).length(),r=1/Ki.setFromMatrixColumn(e,1).length(),a=1/Ki.setFromMatrixColumn(e,2).length();return t[0]=n[0]*s,t[1]=n[1]*s,t[2]=n[2]*s,t[3]=0,t[4]=n[4]*r,t[5]=n[5]*r,t[6]=n[6]*r,t[7]=0,t[8]=n[8]*a,t[9]=n[9]*a,t[10]=n[10]*a,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,n=e.x,s=e.y,r=e.z,a=Math.cos(n),o=Math.sin(n),l=Math.cos(s),c=Math.sin(s),h=Math.cos(r),d=Math.sin(r);if(e.order==="XYZ"){let u=a*h,f=a*d,m=o*h,_=o*d;t[0]=l*h,t[4]=-l*d,t[8]=c,t[1]=f+m*c,t[5]=u-_*c,t[9]=-o*l,t[2]=_-u*c,t[6]=m+f*c,t[10]=a*l}else if(e.order==="YXZ"){let u=l*h,f=l*d,m=c*h,_=c*d;t[0]=u+_*o,t[4]=m*o-f,t[8]=a*c,t[1]=a*d,t[5]=a*h,t[9]=-o,t[2]=f*o-m,t[6]=_+u*o,t[10]=a*l}else if(e.order==="ZXY"){let u=l*h,f=l*d,m=c*h,_=c*d;t[0]=u-_*o,t[4]=-a*d,t[8]=m+f*o,t[1]=f+m*o,t[5]=a*h,t[9]=_-u*o,t[2]=-a*c,t[6]=o,t[10]=a*l}else if(e.order==="ZYX"){let u=a*h,f=a*d,m=o*h,_=o*d;t[0]=l*h,t[4]=m*c-f,t[8]=u*c+_,t[1]=l*d,t[5]=_*c+u,t[9]=f*c-m,t[2]=-c,t[6]=o*l,t[10]=a*l}else if(e.order==="YZX"){let u=a*l,f=a*c,m=o*l,_=o*c;t[0]=l*h,t[4]=_-u*d,t[8]=m*d+f,t[1]=d,t[5]=a*h,t[9]=-o*h,t[2]=-c*h,t[6]=f*d+m,t[10]=u-_*d}else if(e.order==="XZY"){let u=a*l,f=a*c,m=o*l,_=o*c;t[0]=l*h,t[4]=-d,t[8]=c*h,t[1]=u*d+_,t[5]=a*h,t[9]=f*d-m,t[2]=m*d-f,t[6]=o*h,t[10]=_*d+u}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(X0,e,Y0)}lookAt(e,t,n){let s=this.elements;return hn.subVectors(e,t),hn.lengthSq()===0&&(hn.z=1),hn.normalize(),hi.crossVectors(n,hn),hi.lengthSq()===0&&(Math.abs(n.z)===1?hn.x+=1e-4:hn.z+=1e-4,hn.normalize(),hi.crossVectors(n,hn)),hi.normalize(),na.crossVectors(hn,hi),s[0]=hi.x,s[4]=na.x,s[8]=hn.x,s[1]=hi.y,s[5]=na.y,s[9]=hn.y,s[2]=hi.z,s[6]=na.z,s[10]=hn.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,s=t.elements,r=this.elements,a=n[0],o=n[4],l=n[8],c=n[12],h=n[1],d=n[5],u=n[9],f=n[13],m=n[2],_=n[6],p=n[10],g=n[14],y=n[3],S=n[7],v=n[11],w=n[15],T=s[0],x=s[4],E=s[8],I=s[12],R=s[1],L=s[5],D=s[9],U=s[13],B=s[2],V=s[6],J=s[10],G=s[14],z=s[3],q=s[7],Q=s[11],k=s[15];return r[0]=a*T+o*R+l*B+c*z,r[4]=a*x+o*L+l*V+c*q,r[8]=a*E+o*D+l*J+c*Q,r[12]=a*I+o*U+l*G+c*k,r[1]=h*T+d*R+u*B+f*z,r[5]=h*x+d*L+u*V+f*q,r[9]=h*E+d*D+u*J+f*Q,r[13]=h*I+d*U+u*G+f*k,r[2]=m*T+_*R+p*B+g*z,r[6]=m*x+_*L+p*V+g*q,r[10]=m*E+_*D+p*J+g*Q,r[14]=m*I+_*U+p*G+g*k,r[3]=y*T+S*R+v*B+w*z,r[7]=y*x+S*L+v*V+w*q,r[11]=y*E+S*D+v*J+w*Q,r[15]=y*I+S*U+v*G+w*k,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[4],s=e[8],r=e[12],a=e[1],o=e[5],l=e[9],c=e[13],h=e[2],d=e[6],u=e[10],f=e[14],m=e[3],_=e[7],p=e[11],g=e[15],y=l*f-c*u,S=o*f-c*d,v=o*u-l*d,w=a*f-c*h,T=a*u-l*h,x=a*d-o*h;return t*(_*y-p*S+g*v)-n*(m*y-p*w+g*T)+s*(m*S-_*w+g*x)-r*(m*v-_*T+p*x)}determinantAffine(){let e=this.elements,t=e[0],n=e[4],s=e[8],r=e[1],a=e[5],o=e[9],l=e[2],c=e[6],h=e[10];return t*(a*h-o*c)-n*(r*h-o*l)+s*(r*c-a*l)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,n){let s=this.elements;return e.isVector3?(s[12]=e.x,s[13]=e.y,s[14]=e.z):(s[12]=e,s[13]=t,s[14]=n),this}invert(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],a=e[4],o=e[5],l=e[6],c=e[7],h=e[8],d=e[9],u=e[10],f=e[11],m=e[12],_=e[13],p=e[14],g=e[15],y=t*o-n*a,S=t*l-s*a,v=t*c-r*a,w=n*l-s*o,T=n*c-r*o,x=s*c-r*l,E=h*_-d*m,I=h*p-u*m,R=h*g-f*m,L=d*p-u*_,D=d*g-f*_,U=u*g-f*p,B=y*U-S*D+v*L+w*R-T*I+x*E;if(B===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let V=1/B;return e[0]=(o*U-l*D+c*L)*V,e[1]=(s*D-n*U-r*L)*V,e[2]=(_*x-p*T+g*w)*V,e[3]=(u*T-d*x-f*w)*V,e[4]=(l*R-a*U-c*I)*V,e[5]=(t*U-s*R+r*I)*V,e[6]=(p*v-m*x-g*S)*V,e[7]=(h*x-u*v+f*S)*V,e[8]=(a*D-o*R+c*E)*V,e[9]=(n*R-t*D-r*E)*V,e[10]=(m*T-_*v+g*y)*V,e[11]=(d*v-h*T-f*y)*V,e[12]=(o*I-a*L-l*E)*V,e[13]=(t*L-n*I+s*E)*V,e[14]=(_*S-m*w-p*y)*V,e[15]=(h*w-d*S+u*y)*V,this}scale(e){let t=this.elements,n=e.x,s=e.y,r=e.z;return t[0]*=n,t[4]*=s,t[8]*=r,t[1]*=n,t[5]*=s,t[9]*=r,t[2]*=n,t[6]*=s,t[10]*=r,t[3]*=n,t[7]*=s,t[11]*=r,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],n=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],s=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,n,s))}makeTranslation(e,t,n){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,n,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),n=Math.sin(e);return this.set(1,0,0,0,0,t,-n,0,0,n,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,0,n,0,0,1,0,0,-n,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,0,n,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let n=Math.cos(t),s=Math.sin(t),r=1-n,a=e.x,o=e.y,l=e.z,c=r*a,h=r*o;return this.set(c*a+n,c*o-s*l,c*l+s*o,0,c*o+s*l,h*o+n,h*l-s*a,0,c*l-s*o,h*l+s*a,r*l*l+n,0,0,0,0,1),this}makeScale(e,t,n){return this.set(e,0,0,0,0,t,0,0,0,0,n,0,0,0,0,1),this}makeShear(e,t,n,s,r,a){return this.set(1,n,r,0,e,1,a,0,t,s,1,0,0,0,0,1),this}compose(e,t,n){let s=this.elements,r=t._x,a=t._y,o=t._z,l=t._w,c=r+r,h=a+a,d=o+o,u=r*c,f=r*h,m=r*d,_=a*h,p=a*d,g=o*d,y=l*c,S=l*h,v=l*d,w=n.x,T=n.y,x=n.z;return s[0]=(1-(_+g))*w,s[1]=(f+v)*w,s[2]=(m-S)*w,s[3]=0,s[4]=(f-v)*T,s[5]=(1-(u+g))*T,s[6]=(p+y)*T,s[7]=0,s[8]=(m+S)*x,s[9]=(p-y)*x,s[10]=(1-(u+_))*x,s[11]=0,s[12]=e.x,s[13]=e.y,s[14]=e.z,s[15]=1,this}decompose(e,t,n){let s=this.elements;e.x=s[12],e.y=s[13],e.z=s[14];let r=this.determinantAffine();if(r===0)return n.set(1,1,1),t.identity(),this;let a=Ki.set(s[0],s[1],s[2]).length(),o=Ki.set(s[4],s[5],s[6]).length(),l=Ki.set(s[8],s[9],s[10]).length();r<0&&(a=-a),bn.copy(this);let c=1/a,h=1/o,d=1/l;return bn.elements[0]*=c,bn.elements[1]*=c,bn.elements[2]*=c,bn.elements[4]*=h,bn.elements[5]*=h,bn.elements[6]*=h,bn.elements[8]*=d,bn.elements[9]*=d,bn.elements[10]*=d,t.setFromRotationMatrix(bn),n.x=a,n.y=o,n.z=l,this}makePerspective(e,t,n,s,r,a,o=_n,l=!1){let c=this.elements,h=2*r/(t-e),d=2*r/(n-s),u=(t+e)/(t-e),f=(n+s)/(n-s),m,_;if(l)m=r/(a-r),_=a*r/(a-r);else if(o===_n)m=-(a+r)/(a-r),_=-2*a*r/(a-r);else if(o===us)m=-a/(a-r),_=-a*r/(a-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return c[0]=h,c[4]=0,c[8]=u,c[12]=0,c[1]=0,c[5]=d,c[9]=f,c[13]=0,c[2]=0,c[6]=0,c[10]=m,c[14]=_,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(e,t,n,s,r,a,o=_n,l=!1){let c=this.elements,h=2/(t-e),d=2/(n-s),u=-(t+e)/(t-e),f=-(n+s)/(n-s),m,_;if(l)m=1/(a-r),_=a/(a-r);else if(o===_n)m=-2/(a-r),_=-(a+r)/(a-r);else if(o===us)m=-1/(a-r),_=-r/(a-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return c[0]=h,c[4]=0,c[8]=0,c[12]=u,c[1]=0,c[5]=d,c[9]=0,c[13]=f,c[2]=0,c[6]=0,c[10]=m,c[14]=_,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(e){let t=this.elements,n=e.elements;for(let s=0;s<16;s++)if(t[s]!==n[s])return!1;return!0}fromArray(e,t=0){for(let n=0;n<16;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e[t+9]=n[9],e[t+10]=n[10],e[t+11]=n[11],e[t+12]=n[12],e[t+13]=n[13],e[t+14]=n[14],e[t+15]=n[15],e}},Ki=new O,bn=new At,X0=new O(0,0,0),Y0=new O(1,1,1),hi=new O,na=new O,hn=new O,gh=new At,xh=new vn,ni=class i{constructor(e=0,t=0,n=0,s=i.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=n,this._order=s}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,n,s=this._order){return this._x=e,this._y=t,this._z=n,this._order=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,n=!0){let s=e.elements,r=s[0],a=s[4],o=s[8],l=s[1],c=s[5],h=s[9],d=s[2],u=s[6],f=s[10];switch(t){case"XYZ":this._y=Math.asin(mt(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-h,f),this._z=Math.atan2(-a,r)):(this._x=Math.atan2(u,c),this._z=0);break;case"YXZ":this._x=Math.asin(-mt(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(o,f),this._z=Math.atan2(l,c)):(this._y=Math.atan2(-d,r),this._z=0);break;case"ZXY":this._x=Math.asin(mt(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(-d,f),this._z=Math.atan2(-a,c)):(this._y=0,this._z=Math.atan2(l,r));break;case"ZYX":this._y=Math.asin(-mt(d,-1,1)),Math.abs(d)<.9999999?(this._x=Math.atan2(u,f),this._z=Math.atan2(l,r)):(this._x=0,this._z=Math.atan2(-a,c));break;case"YZX":this._z=Math.asin(mt(l,-1,1)),Math.abs(l)<.9999999?(this._x=Math.atan2(-h,c),this._y=Math.atan2(-d,r)):(this._x=0,this._y=Math.atan2(o,f));break;case"XZY":this._z=Math.asin(-mt(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(u,c),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-h,f),this._y=0);break;default:Je("Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,n===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,n){return gh.makeRotationFromQuaternion(e),this.setFromRotationMatrix(gh,t,n)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return xh.setFromEuler(this),this.setFromQuaternion(xh,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};ni.DEFAULT_ORDER="XYZ";var er=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},q0=0,_h=new O,Ji=new vn,Kn=new At,ia=new O,Hs=new O,$0=new O,Z0=new vn,yh=new O(1,0,0),vh=new O(0,1,0),Mh=new O(0,0,1),Sh={type:"added"},K0={type:"removed"},Qi={type:"childadded",child:null},Fl={type:"childremoved",child:null},Bl=!0,Hl=!0,Ct=class i extends zn{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:q0++}),this.uuid=Es(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let e=new O,t=new ni,n=new vn,s=new O(1,1,1);function r(){n.setFromEuler(t,!1)}function a(){t.setFromQuaternion(n,void 0,!1)}t._onChange(r),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:s},modelViewMatrix:{value:new At},normalMatrix:{value:new rt}}),this.matrix=new At,this.matrixWorld=new At,this.matrixAutoUpdate=Bl,this.matrixWorldAutoUpdate=Hl,this.matrixWorldNeedsUpdate=!1,this.layers=new er,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return Ji.setFromAxisAngle(e,t),this.quaternion.multiply(Ji),this}rotateOnWorldAxis(e,t){return Ji.setFromAxisAngle(e,t),this.quaternion.premultiply(Ji),this}rotateX(e){return this.rotateOnAxis(yh,e)}rotateY(e){return this.rotateOnAxis(vh,e)}rotateZ(e){return this.rotateOnAxis(Mh,e)}translateOnAxis(e,t){return _h.copy(e).applyQuaternion(this.quaternion),this.position.add(_h.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(yh,e)}translateY(e){return this.translateOnAxis(vh,e)}translateZ(e){return this.translateOnAxis(Mh,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(Kn.copy(this.matrixWorld).invert())}lookAt(e,t,n){e.isVector3?ia.copy(e):ia.set(e,t,n);let s=this.parent;this.updateWorldMatrix(!0,!1),Hs.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?Kn.lookAt(Hs,ia,this.up):Kn.lookAt(ia,Hs,this.up),this.quaternion.setFromRotationMatrix(Kn),s&&(Kn.extractRotation(s.matrixWorld),Ji.setFromRotationMatrix(Kn),this.quaternion.premultiply(Ji.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(et("Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.removeFromParent(),e.parent=this,this.children.push(e),e.dispatchEvent(Sh),Qi.child=e,this.dispatchEvent(Qi),Qi.child=null):et("Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(K0),Fl.child=e,this.dispatchEvent(Fl),Fl.child=null),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),Kn.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),Kn.multiply(e.parent.matrixWorld)),e.applyMatrix4(Kn),e.removeFromParent(),e.parent=this,this.children.push(e),e.updateWorldMatrix(!1,!0),e.dispatchEvent(Sh),Qi.child=e,this.dispatchEvent(Qi),Qi.child=null,this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let n=0,s=this.children.length;n<s;n++){let a=this.children[n].getObjectByProperty(e,t);if(a!==void 0)return a}}getObjectsByProperty(e,t,n=[]){this[e]===t&&n.push(this);let s=this.children;for(let r=0,a=s.length;r<a;r++)s[r].getObjectsByProperty(e,t,n);return n}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Hs,e,$0),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Hs,Z0,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(e){e(this);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let e=this.pivot;if(e!==null){let t=e.x,n=e.y,s=e.z,r=this.matrix.elements;r[12]+=t-r[0]*t-r[4]*n-r[8]*s,r[13]+=n-r[1]*t-r[5]*n-r[9]*s,r[14]+=s-r[2]*t-r[6]*n-r[10]*s}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].updateMatrixWorld(e)}updateWorldMatrix(e,t,n=!1){let s=this.parent;if(e===!0&&s!==null&&s.updateWorldMatrix(!0,!1)===!0&&(n=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),t===!0){let r=this.children;for(let a=0,o=r.length;a<o;a++)r[a].updateWorldMatrix(!1,!0,n)}return n}toJSON(e){let t=e===void 0||typeof e=="string",n={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let s={};s.uuid=this.uuid,s.type=this.type,s.name=this.name,s.castShadow=this.castShadow,s.receiveShadow=this.receiveShadow,s.visible=this.visible,s.frustumCulled=this.frustumCulled,s.renderOrder=this.renderOrder,s.static=this.static,s.matrixAutoUpdate=this.matrixAutoUpdate,s.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(s.userData=this.userData),s.layers=this.layers.mask,s.matrix=this.matrix.toArray(),s.up=this.up.toArray(),this.pivot!==null&&(s.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(s.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(s.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(s.count=this.count),this.isInstancedMesh&&(s.type="InstancedMesh",s.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(s.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(s.morphTexture=this.morphTexture.toJSON(e))),this.isBatchedMesh&&(s.type="BatchedMesh",s.perObjectFrustumCulled=this.perObjectFrustumCulled,s.sortObjects=this.sortObjects,s.drawRanges=this._drawRanges,s.reservedRanges=this._reservedRanges,s.geometryInfo=this._geometryInfo.map(o=>({...o,boundingBox:o.boundingBox?o.boundingBox.toJSON():void 0,boundingSphere:o.boundingSphere?o.boundingSphere.toJSON():void 0})),s.instanceInfo=this._instanceInfo.map(o=>({...o})),s.availableInstanceIds=this._availableInstanceIds.slice(),s.availableGeometryIds=this._availableGeometryIds.slice(),s.nextIndexStart=this._nextIndexStart,s.nextVertexStart=this._nextVertexStart,s.geometryCount=this._geometryCount,s.maxInstanceCount=this._maxInstanceCount,s.maxVertexCount=this._maxVertexCount,s.maxIndexCount=this._maxIndexCount,s.geometryInitialized=this._geometryInitialized,s.matricesTexture=this._matricesTexture.toJSON(e),s.indirectTexture=this._indirectTexture.toJSON(e),this._colorsTexture!==null&&(s.colorsTexture=this._colorsTexture.toJSON(e)),this.boundingSphere!==null&&(s.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(s.boundingBox=this.boundingBox.toJSON()));function r(o,l){return o[l.uuid]===void 0&&(o[l.uuid]=l.toJSON(e)),l.uuid}if(this.isScene)this.background&&(this.background.isColor?s.background=this.background.toJSON():this.background.isTexture&&(s.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(s.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){s.geometry=r(e.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let l=o.shapes;if(Array.isArray(l))for(let c=0,h=l.length;c<h;c++){let d=l[c];r(e.shapes,d)}else r(e.shapes,l)}}if(this.isSkinnedMesh&&(s.bindMode=this.bindMode,s.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(e.skeletons,this.skeleton),s.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let l=0,c=this.material.length;l<c;l++)o.push(r(e.materials,this.material[l]));s.material=o}else s.material=r(e.materials,this.material);if(this.children.length>0){s.children=[];for(let o=0;o<this.children.length;o++)s.children.push(this.children[o].toJSON(e).object)}if(this.animations.length>0){s.animations=[];for(let o=0;o<this.animations.length;o++){let l=this.animations[o];s.animations.push(r(e.animations,l))}}if(t){let o=a(e.geometries),l=a(e.materials),c=a(e.textures),h=a(e.images),d=a(e.shapes),u=a(e.skeletons),f=a(e.animations),m=a(e.nodes);o.length>0&&(n.geometries=o),l.length>0&&(n.materials=l),c.length>0&&(n.textures=c),h.length>0&&(n.images=h),d.length>0&&(n.shapes=d),u.length>0&&(n.skeletons=u),f.length>0&&(n.animations=f),m.length>0&&(n.nodes=m)}return n.object=s,n;function a(o){let l=[];for(let c in o){let h=o[c];delete h.metadata,l.push(h)}return l}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.pivot=e.pivot!==null?e.pivot.clone():null,this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.static=e.static,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let n=0;n<e.children.length;n++){let s=e.children[n];this.add(s.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return yn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Bl}static set DEFAULT_MATRIX_AUTO_UPDATE(e){yn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Bl=e}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return yn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Hl}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(e){yn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Hl=e}};Ct.DEFAULT_UP=new O(0,1,0);var Mt=class extends Ct{constructor(){super(),this.isGroup=!0,this.type="Group"}},J0={type:"move"},ps=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new Mt,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new Mt,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new O,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new O),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new Mt,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new O,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new O,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let n of e.hand.values())this._getHandJoint(t,n)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,n){let s=null,r=null,a=null,o=this._targetRay,l=this._grip,c=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(c&&e.hand){a=!0;for(let _ of e.hand.values()){let p=t.getJointPose(_,n),g=this._getHandJoint(c,_);p!==null&&(g.matrix.fromArray(p.transform.matrix),g.matrix.decompose(g.position,g.quaternion,g.scale),g.matrixWorldNeedsUpdate=!0,g.jointRadius=p.radius),g.visible=p!==null}let h=c.joints["index-finger-tip"],d=c.joints["thumb-tip"],u=h.position.distanceTo(d.position),f=.02,m=.005;c.inputState.pinching&&u>f+m?(c.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!c.inputState.pinching&&u<=f-m&&(c.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else l!==null&&e.gripSpace&&(r=t.getPose(e.gripSpace,n),r!==null&&(l.matrix.fromArray(r.transform.matrix),l.matrix.decompose(l.position,l.quaternion,l.scale),l.matrixWorldNeedsUpdate=!0,r.linearVelocity?(l.hasLinearVelocity=!0,l.linearVelocity.copy(r.linearVelocity)):l.hasLinearVelocity=!1,r.angularVelocity?(l.hasAngularVelocity=!0,l.angularVelocity.copy(r.angularVelocity)):l.hasAngularVelocity=!1,l.eventsEnabled&&l.dispatchEvent({type:"gripUpdated",data:e,target:this})));o!==null&&(s=t.getPose(e.targetRaySpace,n),s===null&&r!==null&&(s=r),s!==null&&(o.matrix.fromArray(s.transform.matrix),o.matrix.decompose(o.position,o.quaternion,o.scale),o.matrixWorldNeedsUpdate=!0,s.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(s.linearVelocity)):o.hasLinearVelocity=!1,s.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(s.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(J0)))}return o!==null&&(o.visible=s!==null),l!==null&&(l.visible=r!==null),c!==null&&(c.visible=a!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let n=new Mt;n.matrixAutoUpdate=!1,n.visible=!1,e.joints[t.jointName]=n,e.add(n)}return e.joints[t.jointName]}},Uu={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},En={h:0,s:0,l:0},Pi={h:0,s:0,l:0};function zl(i,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?i+(e-i)*6*t:t<1/2?e:t<2/3?i+(e-i)*6*(2/3-t):i}var ie=class{constructor(e,t,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,n)}set(e,t,n){if(t===void 0&&n===void 0){let s=e;s&&s.isColor?this.copy(s):typeof s=="number"?this.setHex(s):typeof s=="string"&&this.setStyle(s)}else this.setRGB(e,t,n);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=yt){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,_t.colorSpaceToWorking(this,t),this}setRGB(e,t,n,s=_t.workingColorSpace){return this.r=e,this.g=t,this.b=n,_t.colorSpaceToWorking(this,s),this}setHSL(e,t,n,s=_t.workingColorSpace){if(e=H0(e,1),t=mt(t,0,1),n=mt(n,0,1),t===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+t):n+t-n*t,a=2*n-r;this.r=zl(a,r,e+1/3),this.g=zl(a,r,e),this.b=zl(a,r,e-1/3)}return _t.colorSpaceToWorking(this,s),this}setStyle(e,t=yt){function n(r){r!==void 0&&parseFloat(r)<1&&Je("Color: Alpha component of "+e+" will be ignored.")}let s;if(s=/^(\w+)\(([^\)]*)\)/.exec(e)){let r,a=s[1],o=s[2];switch(a){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,t);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,t);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,t);break;default:Je("Color: Unknown color model "+e)}}else if(s=/^\#([A-Fa-f\d]+)$/.exec(e)){let r=s[1],a=r.length;if(a===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,t);if(a===6)return this.setHex(parseInt(r,16),t);Je("Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=yt){let n=Uu[e.toLowerCase()];return n!==void 0?this.setHex(n,t):Je("Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=ti(e.r),this.g=ti(e.g),this.b=ti(e.b),this}copyLinearToSRGB(e){return this.r=cs(e.r),this.g=cs(e.g),this.b=cs(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=yt){return _t.workingToColorSpace(tn.copy(this),e),Math.round(mt(tn.r*255,0,255))*65536+Math.round(mt(tn.g*255,0,255))*256+Math.round(mt(tn.b*255,0,255))}getHexString(e=yt){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=_t.workingColorSpace){_t.workingToColorSpace(tn.copy(this),t);let n=tn.r,s=tn.g,r=tn.b,a=Math.max(n,s,r),o=Math.min(n,s,r),l,c,h=(o+a)/2;if(o===a)l=0,c=0;else{let d=a-o;switch(c=h<=.5?d/(a+o):d/(2-a-o),a){case n:l=(s-r)/d+(s<r?6:0);break;case s:l=(r-n)/d+2;break;case r:l=(n-s)/d+4;break}l/=6}return e.h=l,e.s=c,e.l=h,e}getRGB(e,t=_t.workingColorSpace){return _t.workingToColorSpace(tn.copy(this),t),e.r=tn.r,e.g=tn.g,e.b=tn.b,e}getStyle(e=yt){_t.workingToColorSpace(tn.copy(this),e);let t=tn.r,n=tn.g,s=tn.b;return e!==yt?`color(${e} ${t.toFixed(3)} ${n.toFixed(3)} ${s.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(n*255)},${Math.round(s*255)})`}offsetHSL(e,t,n){return this.getHSL(En),this.setHSL(En.h+e,En.s+t,En.l+n)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,n){return this.r=e.r+(t.r-e.r)*n,this.g=e.g+(t.g-e.g)*n,this.b=e.b+(t.b-e.b)*n,this}lerpHSL(e,t){this.getHSL(En),e.getHSL(Pi),En.s===0&&(En.h=Pi.h),Pi.s===0&&(Pi.h=En.h);let n=Ll(En.h,Pi.h,t),s=Ll(En.s,Pi.s,t),r=Ll(En.l,Pi.l,t);return this.setHSL(n,s,r),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,n=this.g,s=this.b,r=e.elements;return this.r=r[0]*t+r[3]*n+r[6]*s,this.g=r[1]*t+r[4]*n+r[7]*s,this.b=r[2]*t+r[5]*n+r[8]*s,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},tn=new ie;ie.NAMES=Uu;var tr=class i{constructor(e,t=25e-5){this.isFogExp2=!0,this.name="",this.color=new ie(e),this.density=t}clone(){return new i(this.color,this.density)}toJSON(){return{type:"FogExp2",name:this.name,color:this.color.getHex(),density:this.density}}};var nr=class extends Ct{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new ni,this.environmentIntensity=1,this.environmentRotation=new ni,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),this.background=e.background!==null?e.background.clone():null,this.environment=e.environment!==null?e.environment.clone():null,this.fog=e.fog!==null?e.fog.clone():null,this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,this.backgroundRotation.copy(e.backgroundRotation),this.environmentIntensity=e.environmentIntensity,this.environmentRotation.copy(e.environmentRotation),this.overrideMaterial=e.overrideMaterial!==null?e.overrideMaterial.clone():null,this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),t.object.backgroundBlurriness=this.backgroundBlurriness,t.object.backgroundIntensity=this.backgroundIntensity,t.object.backgroundRotation=this.backgroundRotation.toArray(),t.object.environmentIntensity=this.environmentIntensity,t.object.environmentRotation=this.environmentRotation.toArray(),t}},Tn=new O,Jn=new O,kl=new O,Qn=new O,ji=new O,es=new O,bh=new O,Gl=new O,Vl=new O,Wl=new O,Xl=new Dt,Yl=new Dt,ql=new Dt,ir=class i{constructor(e=new O,t=new O,n=new O){this.a=e,this.b=t,this.c=n}static getNormal(e,t,n,s){s.subVectors(n,t),Tn.subVectors(e,t),s.cross(Tn);let r=s.lengthSq();return r>0?s.multiplyScalar(1/Math.sqrt(r)):s.set(0,0,0)}static getBarycoord(e,t,n,s,r){Tn.subVectors(s,t),Jn.subVectors(n,t),kl.subVectors(e,t);let a=Tn.dot(Tn),o=Tn.dot(Jn),l=Tn.dot(kl),c=Jn.dot(Jn),h=Jn.dot(kl),d=a*c-o*o;if(d===0)return r.set(0,0,0),null;let u=1/d,f=(c*l-o*h)*u,m=(a*h-o*l)*u;return r.set(1-f-m,m,f)}static containsPoint(e,t,n,s){return this.getBarycoord(e,t,n,s,Qn)===null?!1:Qn.x>=0&&Qn.y>=0&&Qn.x+Qn.y<=1}static getInterpolation(e,t,n,s,r,a,o,l){return this.getBarycoord(e,t,n,s,Qn)===null?(l.x=0,l.y=0,"z"in l&&(l.z=0),"w"in l&&(l.w=0),null):(l.setScalar(0),l.addScaledVector(r,Qn.x),l.addScaledVector(a,Qn.y),l.addScaledVector(o,Qn.z),l)}static getInterpolatedAttribute(e,t,n,s,r,a){return Xl.setScalar(0),Yl.setScalar(0),ql.setScalar(0),Xl.fromBufferAttribute(e,t),Yl.fromBufferAttribute(e,n),ql.fromBufferAttribute(e,s),a.setScalar(0),a.addScaledVector(Xl,r.x),a.addScaledVector(Yl,r.y),a.addScaledVector(ql,r.z),a}static isFrontFacing(e,t,n,s){return Tn.subVectors(n,t),Jn.subVectors(e,t),Tn.cross(Jn).dot(s)<0}set(e,t,n){return this.a.copy(e),this.b.copy(t),this.c.copy(n),this}setFromPointsAndIndices(e,t,n,s){return this.a.copy(e[t]),this.b.copy(e[n]),this.c.copy(e[s]),this}setFromAttributeAndIndices(e,t,n,s){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,n),this.c.fromBufferAttribute(e,s),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return Tn.subVectors(this.c,this.b),Jn.subVectors(this.a,this.b),Tn.cross(Jn).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return i.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return i.getBarycoord(e,this.a,this.b,this.c,t)}getInterpolation(e,t,n,s,r){return i.getInterpolation(e,this.a,this.b,this.c,t,n,s,r)}containsPoint(e){return i.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return i.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let n=this.a,s=this.b,r=this.c,a,o;ji.subVectors(s,n),es.subVectors(r,n),Gl.subVectors(e,n);let l=ji.dot(Gl),c=es.dot(Gl);if(l<=0&&c<=0)return t.copy(n);Vl.subVectors(e,s);let h=ji.dot(Vl),d=es.dot(Vl);if(h>=0&&d<=h)return t.copy(s);let u=l*d-h*c;if(u<=0&&l>=0&&h<=0&&l-h>0)return a=l/(l-h),t.copy(n).addScaledVector(ji,a);Wl.subVectors(e,r);let f=ji.dot(Wl),m=es.dot(Wl);if(m>=0&&f<=m)return t.copy(r);let _=f*c-l*m;if(_<=0&&c>=0&&m<=0)return o=c/(c-m),t.copy(n).addScaledVector(es,o);let p=h*m-f*d;if(p<=0&&d-h>=0&&f-m>=0)return bh.subVectors(r,s),o=(d-h)/(d-h+(f-m)),t.copy(s).addScaledVector(bh,o);let g=1/(p+_+u);return a=_*g,o=u*g,t.copy(n).addScaledVector(ji,a).addScaledVector(es,o)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},kn=class{constructor(e=new O(1/0,1/0,1/0),t=new O(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t+=3)this.expandByPoint(wn.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,n=e.count;t<n;t++)this.expandByPoint(wn.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let n=wn.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(n),this.max.copy(e).add(n),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let n=e.geometry;if(n!==void 0){let r=n.getAttribute("position");if(t===!0&&r!==void 0&&e.isInstancedMesh!==!0&&e.isBatchedMesh!==!0)for(let a=0,o=r.count;a<o;a++)e.isMesh===!0?e.getVertexPosition(a,wn):wn.fromBufferAttribute(r,a),wn.applyMatrix4(e.matrixWorld),this.expandByPoint(wn);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),sa.copy(e.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),sa.copy(n.boundingBox)),sa.applyMatrix4(e.matrixWorld),this.union(sa)}let s=e.children;for(let r=0,a=s.length;r<a;r++)this.expandByObject(s[r],t);return this}containsPoint(e){return e.x>=this.min.x&&e.x<=this.max.x&&e.y>=this.min.y&&e.y<=this.max.y&&e.z>=this.min.z&&e.z<=this.max.z}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return e.max.x>=this.min.x&&e.min.x<=this.max.x&&e.max.y>=this.min.y&&e.min.y<=this.max.y&&e.max.z>=this.min.z&&e.min.z<=this.max.z}intersectsSphere(e){return e.isEmpty()?!1:(this.clampPoint(e.center,wn),wn.distanceToSquared(e.center)<=e.radius*e.radius)}intersectsPlane(e){let t,n;return e.normal.x>0?(t=e.normal.x*this.min.x,n=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,n=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,n+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,n+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,n+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,n+=e.normal.z*this.min.z),t<=-e.constant&&n>=-e.constant}intersectsTriangle(e){if(this.isEmpty()||(this.getCenter(zs),ra.subVectors(this.max,zs),ts.subVectors(e.a,zs),ns.subVectors(e.b,zs),is.subVectors(e.c,zs),!$l(Q0,ts,ns,is,ra)))return!1;ui.subVectors(ns,ts),di.subVectors(is,ns),Ii.subVectors(ts,is);let t=[0,-ui.z,ui.y,0,-di.z,di.y,0,-Ii.z,Ii.y,ui.z,0,-ui.x,di.z,0,-di.x,Ii.z,0,-Ii.x,-ui.y,ui.x,0,-di.y,di.x,0,-Ii.y,Ii.x,0];return $l(t,ts,ns,is,ra)?(aa.crossVectors(ui,di),t=[aa.x,aa.y,aa.z],$l(t,ts,ns,is,ra)):!1}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,wn).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(wn).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(jn[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),jn[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),jn[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),jn[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),jn[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),jn[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),jn[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),jn[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(jn),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(e){return this.min.fromArray(e.min),this.max.fromArray(e.max),this}},jn=[new O,new O,new O,new O,new O,new O,new O,new O],wn=new O,sa=new kn,ts=new O,ns=new O,is=new O,ui=new O,di=new O,Ii=new O,zs=new O,ra=new O,aa=new O,Li=new O,Q0=[1,0,0,0,1,0,0,0,1];function $l(i,e,t,n,s){for(let r=0,a=i.length-3;r<=a;r+=3){Li.fromArray(i,r);let o=s.x*Math.abs(Li.x)+s.y*Math.abs(Li.y)+s.z*Math.abs(Li.z),l=e.dot(Li),c=t.dot(Li),h=n.dot(Li);if(Math.max(-Math.max(l,c,h),Math.min(l,c,h))>o)return!1}return!0}var Wt=new O,oa=new Ee,j0=0,ot=class extends zn{constructor(e,t,n=!1){if(super(),Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:j0++}),this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=n,this.usage=Pu,this.updateRanges=[],this.gpuType=mn,this.version=0,this._normalizationScale=e!==void 0?Fc(e):void 0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this._normalizationScale=e._normalizationScale,this}copyAt(e,t,n){e*=this.itemSize,n*=t.itemSize;for(let s=0,r=this.itemSize;s<r;s++)this.array[e+s]=t.array[n+s];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,n=this.count;t<n;t++)oa.fromBufferAttribute(this,t),oa.applyMatrix3(e),this.setXY(t,oa.x,oa.y);else if(this.itemSize===3)for(let t=0,n=this.count;t<n;t++)Wt.fromBufferAttribute(this,t),Wt.applyMatrix3(e),this.setXYZ(t,Wt.x,Wt.y,Wt.z);return this}applyMatrix4(e){for(let t=0,n=this.count;t<n;t++)Wt.fromBufferAttribute(this,t),Wt.applyMatrix4(e),this.setXYZ(t,Wt.x,Wt.y,Wt.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)Wt.fromBufferAttribute(this,t),Wt.applyNormalMatrix(e),this.setXYZ(t,Wt.x,Wt.y,Wt.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)Wt.fromBufferAttribute(this,t),Wt.transformDirection(e),this.setXYZ(t,Wt.x,Wt.y,Wt.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let n=this.array[e*this.itemSize+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.array[e*this.itemSize+t]=n,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=this._denormalize(t)),t}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=this._denormalize(t)),t}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=this._denormalize(t)),t}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=this._denormalize(t)),t}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,n){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.array[e+0]=t,this.array[e+1]=n,this}setXYZ(e,t,n,s){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=s,this}setXYZW(e,t,n,s,r){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s),r=this._normalize(r)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=s,this.array[e+3]=r,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return e.name=this.name,e.usage=this.usage,e.gpuType=this.gpuType,e}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):z0(e,this.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):k0(e,this.array)}};var sr=class extends ot{constructor(e,t,n){super(new Uint16Array(e),t,n)}};var rr=class extends ot{constructor(e,t,n){super(new Uint32Array(e),t,n)}};var ut=class extends ot{constructor(e,t,n){super(new Float32Array(e),t,n)}},ed=new kn,ks=new O,Zl=new O,Gn=class{constructor(e=new O,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let n=this.center;t!==void 0?n.copy(t):ed.setFromPoints(e).getCenter(n);let s=0;for(let r=0,a=e.length;r<a;r++)s=Math.max(s,n.distanceToSquared(e[r]));return this.radius=Math.sqrt(s),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return this.radius>=0&&e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){if(this.isEmpty()||e.isEmpty())return!1;let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let n=this.center.distanceToSquared(e);return t.copy(e),n>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;ks.subVectors(e,this.center);let t=ks.lengthSq();if(t>this.radius*this.radius){let n=Math.sqrt(t),s=(n-this.radius)*.5;this.center.addScaledVector(ks,s/n),this.radius+=s}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(Zl.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(ks.copy(e.center).add(Zl)),this.expandByPoint(ks.copy(e.center).sub(Zl))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(e){return this.radius=e.radius,this.center.fromArray(e.center),this}},td=0,xn=new At,Kl=new Ct,ss=new O,un=new kn,Gs=new kn,Fn=new O,la=new O,ca=new O,bt=class i extends zn{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:td++}),this.uuid=Es(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(O0(e)?rr:sr)(e,1):this.index=e,this}setIndirect(e,t=0){return this.indirect=e,this.indirectOffset=t,this}getIndirect(){return this.indirect}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,n=0){this.groups.push({start:e,count:t,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new rt().getNormalMatrix(e);n.applyNormalMatrix(r),n.needsUpdate=!0}let s=this.attributes.tangent;return s!==void 0&&(s.transformDirection(e),s.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(e){return xn.makeRotationFromQuaternion(e),this.applyMatrix4(xn),this}rotateX(e){return xn.makeRotationX(e),this.applyMatrix4(xn),this}rotateY(e){return xn.makeRotationY(e),this.applyMatrix4(xn),this}rotateZ(e){return xn.makeRotationZ(e),this.applyMatrix4(xn),this}translate(e,t,n){return xn.makeTranslation(e,t,n),this.applyMatrix4(xn),this}scale(e,t,n){return xn.makeScale(e,t,n),this.applyMatrix4(xn),this}lookAt(e){return Kl.lookAt(e),Kl.updateMatrix(),this.applyMatrix4(Kl.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(ss).negate(),this.translate(ss.x,ss.y,ss.z),this}setFromPoints(e){let t=this.getAttribute("position");if(t===void 0){let n=[];for(let s=0,r=e.length;s<r;s++){let a=e[s];n.push(a.x,a.y,a.z||0)}this.setAttribute("position",new ut(n,3))}else{let n=Math.min(e.length,t.count);for(let s=0;s<n;s++){let r=e[s];t.setXYZ(s,r.x,r.y,r.z||0)}e.length>t.count&&Je("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),t.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new kn);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){et("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new O(-1/0,-1/0,-1/0),new O(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let n=0,s=t.length;n<s;n++){let r=t[n];un.setFromBufferAttribute(r),this.morphTargetsRelative?(la.addVectors(this.boundingBox.min,un.min),ca.addVectors(this.boundingBox.max,un.max),this.boundingBox.expandByPoint(la),this.boundingBox.expandByPoint(ca)):(this.boundingBox.expandByPoint(un.min),this.boundingBox.expandByPoint(un.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&et('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new Gn);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){et("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new O,1/0);return}if(e){let n=this.boundingSphere.center;if(un.setFromBufferAttribute(e),t)for(let r=0,a=t.length;r<a;r++){let o=t[r];Gs.setFromBufferAttribute(o),this.morphTargetsRelative?(la.addVectors(un.min,Gs.min),ca.addVectors(un.max,Gs.max),un.expandByPoint(la),un.expandByPoint(ca)):(un.expandByPoint(Gs.min),un.expandByPoint(Gs.max))}un.getCenter(n);let s=0;for(let r=0,a=e.count;r<a;r++)Fn.fromBufferAttribute(e,r),s=Math.max(s,n.distanceToSquared(Fn));if(t)for(let r=0,a=t.length;r<a;r++){let o=t[r],l=this.morphTargetsRelative;for(let c=0,h=o.count;c<h;c++)Fn.fromBufferAttribute(o,c),l&&(ss.fromBufferAttribute(e,c),Fn.add(ss)),s=Math.max(s,n.distanceToSquared(Fn))}this.boundingSphere.radius=Math.sqrt(s),isNaN(this.boundingSphere.radius)&&et('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){et("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=t.position,s=t.normal,r=t.uv,a=this.getAttribute("tangent");(a===void 0||a.count!==n.count)&&(a=new ot(new Float32Array(4*n.count),4),this.setAttribute("tangent",a));let o=[],l=[],c=new Uint8Array(n.count);for(let I=0;I<n.count;I++)o[I]=new O,l[I]=new O;let h=new O,d=new O,u=new O,f=new Ee,m=new Ee,_=new Ee,p=new O,g=new O;function y(I,R,L){c[I]=c[R]=c[L]=1,h.fromBufferAttribute(n,I),d.fromBufferAttribute(n,R),u.fromBufferAttribute(n,L),f.fromBufferAttribute(r,I),m.fromBufferAttribute(r,R),_.fromBufferAttribute(r,L),d.sub(h),u.sub(h),m.sub(f),_.sub(f);let D=1/(m.x*_.y-_.x*m.y);isFinite(D)&&(p.copy(d).multiplyScalar(_.y).addScaledVector(u,-m.y).multiplyScalar(D),g.copy(u).multiplyScalar(m.x).addScaledVector(d,-_.x).multiplyScalar(D),o[I].add(p),o[R].add(p),o[L].add(p),l[I].add(g),l[R].add(g),l[L].add(g))}let S=this.groups;S.length===0&&(S=[{start:0,count:e.count}]);for(let I=0,R=S.length;I<R;++I){let L=S[I],D=L.start,U=L.count;for(let B=D,V=Math.min(e.count,D+U);B<V;B+=3)y(e.getX(B+0),e.getX(B+1),e.getX(B+2))}let v=new O,w=new O,T=new O,x=new O;function E(I){T.fromBufferAttribute(s,I),x.copy(T);let R=o[I];v.copy(R),v.sub(T.multiplyScalar(T.dot(R))).normalize(),v.lengthSq()===0&&(Math.abs(x.x)<.9?v.set(1,0,0):v.set(0,1,0),v.crossVectors(x,v).normalize()),w.crossVectors(x,R);let D=w.dot(l[I])<0?-1:1;a.setXYZW(I,v.x,v.y,v.z,D)}for(let I=0,R=n.count;I<R;++I)c[I]&&E(I);this._transformed=!0}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==t.count)n=new ot(new Float32Array(t.count*3),3),this.setAttribute("normal",n);else for(let u=0,f=n.count;u<f;u++)n.setXYZ(u,0,0,0);let s=new O,r=new O,a=new O,o=new O,l=new O,c=new O,h=new O,d=new O;if(e)for(let u=0,f=e.count;u<f;u+=3){let m=e.getX(u+0),_=e.getX(u+1),p=e.getX(u+2);s.fromBufferAttribute(t,m),r.fromBufferAttribute(t,_),a.fromBufferAttribute(t,p),h.subVectors(a,r),d.subVectors(s,r),h.cross(d),o.fromBufferAttribute(n,m),l.fromBufferAttribute(n,_),c.fromBufferAttribute(n,p),o.add(h),l.add(h),c.add(h),n.setXYZ(m,o.x,o.y,o.z),n.setXYZ(_,l.x,l.y,l.z),n.setXYZ(p,c.x,c.y,c.z)}else for(let u=0,f=t.count;u<f;u+=3)s.fromBufferAttribute(t,u+0),r.fromBufferAttribute(t,u+1),a.fromBufferAttribute(t,u+2),h.subVectors(a,r),d.subVectors(s,r),h.cross(d),n.setXYZ(u+0,h.x,h.y,h.z),n.setXYZ(u+1,h.x,h.y,h.z),n.setXYZ(u+2,h.x,h.y,h.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,n=e.count;t<n;t++)Fn.fromBufferAttribute(e,t),Fn.normalize(),e.setXYZ(t,Fn.x,Fn.y,Fn.z)}toNonIndexed(){function e(o,l){let c=o.array,h=o.itemSize,d=o.normalized,u=new c.constructor(l.length*h),f=0,m=0;for(let _=0,p=l.length;_<p;_++){o.isInterleavedBufferAttribute?f=l[_]*o.data.stride+o.offset:f=l[_]*h;for(let g=0;g<h;g++)u[m++]=c[f++]}return new ot(u,h,d)}if(this.index===null)return Je("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new i,n=this.index.array,s=this.attributes;for(let o in s){let l=s[o],c=e(l,n);t.setAttribute(o,c)}let r=this.morphAttributes;for(let o in r){let l=[],c=r[o];for(let h=0,d=c.length;h<d;h++){let u=c[h],f=e(u,n);l.push(f)}t.morphAttributes[o]=l}t.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,l=a.length;o<l;o++){let c=a[o];t.addGroup(c.start,c.count,c.materialIndex)}return t}toJSON(){let e={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,e.name=this.name,Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let l=this.parameters;for(let c in l)l[c]!==void 0&&(e[c]=l[c]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let n=this.attributes;for(let l in n){let c=n[l];e.data.attributes[l]=c.toJSON(e.data)}let s={},r=!1;for(let l in this.morphAttributes){let c=this.morphAttributes[l],h=[];for(let d=0,u=c.length;d<u;d++){let f=c[d];h.push(f.toJSON(e.data))}h.length>0&&(s[l]=h,r=!0)}r&&(e.data.morphAttributes=s,e.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(e.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(e.data.boundingSphere=o.toJSON()),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let n=e.index;n!==null&&this.setIndex(n.clone());let s=e.attributes;for(let c in s){let h=s[c];this.setAttribute(c,h.clone(t))}let r=e.morphAttributes;for(let c in r){let h=[],d=r[c];for(let u=0,f=d.length;u<f;u++)h.push(d[u].clone(t));this.morphAttributes[c]=h}this.morphTargetsRelative=e.morphTargetsRelative;let a=e.groups;for(let c=0,h=a.length;c<h;c++){let d=a[c];this.addGroup(d.start,d.count,d.materialIndex)}let o=e.boundingBox;o!==null&&(this.boundingBox=o.clone());let l=e.boundingSphere;return l!==null&&(this.boundingSphere=l.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this._transformed=e._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}};var Jl=new O,nd=new O,id=new rt,An=class{constructor(e=new O(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,n,s){return this.normal.set(e,t,n),this.constant=s,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,n){let s=Jl.subVectors(n,t).cross(nd.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(s,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t,n=!0){let s=e.delta(Jl),r=this.normal.dot(s);if(r===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let a=-(e.start.dot(this.normal)+this.constant)/r;return n===!0&&(a<0||a>1)?null:t.copy(e.start).addScaledVector(s,a)}intersectsLine(e){let t=this.distanceToPoint(e.start),n=this.distanceToPoint(e.end);return t<0&&n>0||n<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let n=t||id.getNormalMatrix(e),s=this.coplanarPoint(Jl).applyMatrix4(e),r=this.normal.applyMatrix3(n).normalize();return this.constant=-s.dot(r),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(e){return this.normal.fromArray(e.normal),this.constant=e.constant,this}},sd=0,Vn=class extends zn{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:sd++}),this.uuid=Es(),this.name="",this.type="Material",this.blending=vi,this.side=yi,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=vc,this.blendDst=Mc,this.blendEquation=ki,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new ie(0,0,0),this.blendAlpha=0,this.depthFunc=hs,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Eu,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=Ua,this.stencilZFail=Ua,this.stencilZPass=Ua,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let n=e[t];if(n===void 0){Je(`Material: parameter '${t}' has value of undefined.`);continue}let s=this[t];if(s===void 0){Je(`Material: '${t}' is not a property of THREE.${this.type}.`);continue}s&&s.isColor?s.set(n):s&&s.isVector2&&n&&n.isVector2||s&&s.isEuler&&n&&n.isEuler||s&&s.isVector3&&n&&n.isVector3?s.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(e).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(e).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(e).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(e).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(e).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(e).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(e).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(e).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function s(r){let a=[];for(let o in r){let l=r[o];delete l.metadata,a.push(l)}return a}if(t){let r=s(e.textures),a=s(e.images);r.length>0&&(n.textures=r),a.length>0&&(n.images=a)}return n}fromJSON(e,t){if(e.uuid!==void 0&&(this.uuid=e.uuid),e.name!==void 0&&(this.name=e.name),e.color!==void 0&&this.color!==void 0&&this.color.setHex(e.color),e.roughness!==void 0&&(this.roughness=e.roughness),e.metalness!==void 0&&(this.metalness=e.metalness),e.sheen!==void 0&&(this.sheen=e.sheen),e.sheenColor!==void 0&&(this.sheenColor=new ie().setHex(e.sheenColor)),e.sheenRoughness!==void 0&&(this.sheenRoughness=e.sheenRoughness),e.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(e.emissive),e.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(e.specular),e.specularIntensity!==void 0&&(this.specularIntensity=e.specularIntensity),e.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(e.specularColor),e.shininess!==void 0&&(this.shininess=e.shininess),e.clearcoat!==void 0&&(this.clearcoat=e.clearcoat),e.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=e.clearcoatRoughness),e.diffuseRoughness!==void 0&&(this.diffuseRoughness=e.diffuseRoughness),e.dispersion!==void 0&&(this.dispersion=e.dispersion),e.retroreflectivity!==void 0&&(this.retroreflectivity=e.retroreflectivity),e.iridescence!==void 0&&(this.iridescence=e.iridescence),e.iridescenceIOR!==void 0&&(this.iridescenceIOR=e.iridescenceIOR),e.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum),e.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum),e.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=e.iridescenceThicknessRange[1]),e.transmission!==void 0&&(this.transmission=e.transmission),e.thickness!==void 0&&(this.thickness=e.thickness),e.attenuationDistance!==void 0&&(this.attenuationDistance=e.attenuationDistance===null?1/0:e.attenuationDistance),e.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(e.attenuationColor),e.anisotropy!==void 0&&(this.anisotropy=e.anisotropy),e.anisotropyRotation!==void 0&&(this.anisotropyRotation=e.anisotropyRotation),e.fog!==void 0&&(this.fog=e.fog),e.flatShading!==void 0&&(this.flatShading=e.flatShading),e.blending!==void 0&&(this.blending=e.blending),e.combine!==void 0&&(this.combine=e.combine),e.side!==void 0&&(this.side=e.side),e.shadowSide!==void 0&&(this.shadowSide=e.shadowSide),e.opacity!==void 0&&(this.opacity=e.opacity),e.transparent!==void 0&&(this.transparent=e.transparent),e.alphaTest!==void 0&&(this.alphaTest=e.alphaTest),e.alphaHash!==void 0&&(this.alphaHash=e.alphaHash),e.depthFunc!==void 0&&(this.depthFunc=e.depthFunc),e.depthTest!==void 0&&(this.depthTest=e.depthTest),e.depthWrite!==void 0&&(this.depthWrite=e.depthWrite),e.colorWrite!==void 0&&(this.colorWrite=e.colorWrite),e.clippingPlanes!==void 0&&(this.clippingPlanes=e.clippingPlanes.map(n=>new An().fromJSON(n))),e.clipIntersection!==void 0&&(this.clipIntersection=e.clipIntersection),e.clipShadows!==void 0&&(this.clipShadows=e.clipShadows),e.depthPacking!==void 0&&(this.depthPacking=e.depthPacking),e.blendSrc!==void 0&&(this.blendSrc=e.blendSrc),e.blendDst!==void 0&&(this.blendDst=e.blendDst),e.blendEquation!==void 0&&(this.blendEquation=e.blendEquation),e.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=e.blendSrcAlpha),e.blendDstAlpha!==void 0&&(this.blendDstAlpha=e.blendDstAlpha),e.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=e.blendEquationAlpha),e.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(e.blendColor),e.blendAlpha!==void 0&&(this.blendAlpha=e.blendAlpha),e.stencilWriteMask!==void 0&&(this.stencilWriteMask=e.stencilWriteMask),e.stencilFunc!==void 0&&(this.stencilFunc=e.stencilFunc),e.stencilRef!==void 0&&(this.stencilRef=e.stencilRef),e.stencilFuncMask!==void 0&&(this.stencilFuncMask=e.stencilFuncMask),e.stencilFail!==void 0&&(this.stencilFail=e.stencilFail),e.stencilZFail!==void 0&&(this.stencilZFail=e.stencilZFail),e.stencilZPass!==void 0&&(this.stencilZPass=e.stencilZPass),e.stencilWrite!==void 0&&(this.stencilWrite=e.stencilWrite),e.wireframe!==void 0&&(this.wireframe=e.wireframe),e.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=e.wireframeLinewidth),e.wireframeLinecap!==void 0&&(this.wireframeLinecap=e.wireframeLinecap),e.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=e.wireframeLinejoin),e.rotation!==void 0&&(this.rotation=e.rotation),e.linewidth!==void 0&&(this.linewidth=e.linewidth),e.linecap!==void 0&&(this.linecap=e.linecap),e.linejoin!==void 0&&(this.linejoin=e.linejoin),e.dashSize!==void 0&&(this.dashSize=e.dashSize),e.gapSize!==void 0&&(this.gapSize=e.gapSize),e.scale!==void 0&&(this.scale=e.scale),e.polygonOffset!==void 0&&(this.polygonOffset=e.polygonOffset),e.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=e.polygonOffsetFactor),e.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=e.polygonOffsetUnits),e.dithering!==void 0&&(this.dithering=e.dithering),e.alphaToCoverage!==void 0&&(this.alphaToCoverage=e.alphaToCoverage),e.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=e.premultipliedAlpha),e.forceSinglePass!==void 0&&(this.forceSinglePass=e.forceSinglePass),e.allowOverride!==void 0&&(this.allowOverride=e.allowOverride),e.visible!==void 0&&(this.visible=e.visible),e.toneMapped!==void 0&&(this.toneMapped=e.toneMapped),e.userData!==void 0&&(this.userData=e.userData),e.vertexColors!==void 0&&(typeof e.vertexColors=="number"?this.vertexColors=e.vertexColors>0:this.vertexColors=e.vertexColors),e.size!==void 0&&(this.size=e.size),e.sizeAttenuation!==void 0&&(this.sizeAttenuation=e.sizeAttenuation),e.map!==void 0&&(this.map=t[e.map]||null),e.matcap!==void 0&&(this.matcap=t[e.matcap]||null),e.alphaMap!==void 0&&(this.alphaMap=t[e.alphaMap]||null),e.bumpMap!==void 0&&(this.bumpMap=t[e.bumpMap]||null),e.bumpScale!==void 0&&(this.bumpScale=e.bumpScale),e.normalMap!==void 0&&(this.normalMap=t[e.normalMap]||null),e.normalMapType!==void 0&&(this.normalMapType=e.normalMapType),e.normalScale!==void 0){let n=e.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new Ee().fromArray(n)}return e.displacementMap!==void 0&&(this.displacementMap=t[e.displacementMap]||null),e.displacementScale!==void 0&&(this.displacementScale=e.displacementScale),e.displacementBias!==void 0&&(this.displacementBias=e.displacementBias),e.roughnessMap!==void 0&&(this.roughnessMap=t[e.roughnessMap]||null),e.metalnessMap!==void 0&&(this.metalnessMap=t[e.metalnessMap]||null),e.emissiveMap!==void 0&&(this.emissiveMap=t[e.emissiveMap]||null),e.emissiveIntensity!==void 0&&(this.emissiveIntensity=e.emissiveIntensity),e.specularMap!==void 0&&(this.specularMap=t[e.specularMap]||null),e.specularIntensityMap!==void 0&&(this.specularIntensityMap=t[e.specularIntensityMap]||null),e.specularColorMap!==void 0&&(this.specularColorMap=t[e.specularColorMap]||null),e.envMap!==void 0&&(this.envMap=t[e.envMap]||null),e.envMapRotation!==void 0&&this.envMapRotation.fromArray(e.envMapRotation),e.envMapIntensity!==void 0&&(this.envMapIntensity=e.envMapIntensity),e.reflectivity!==void 0&&(this.reflectivity=e.reflectivity),e.refractionRatio!==void 0&&(this.refractionRatio=e.refractionRatio),e.lightMap!==void 0&&(this.lightMap=t[e.lightMap]||null),e.lightMapIntensity!==void 0&&(this.lightMapIntensity=e.lightMapIntensity),e.aoMap!==void 0&&(this.aoMap=t[e.aoMap]||null),e.aoMapIntensity!==void 0&&(this.aoMapIntensity=e.aoMapIntensity),e.gradientMap!==void 0&&(this.gradientMap=t[e.gradientMap]||null),e.clearcoatMap!==void 0&&(this.clearcoatMap=t[e.clearcoatMap]||null),e.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=t[e.clearcoatRoughnessMap]||null),e.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=t[e.clearcoatNormalMap]||null),e.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new Ee().fromArray(e.clearcoatNormalScale)),e.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=t[e.diffuseRoughnessMap]||null),e.iridescenceMap!==void 0&&(this.iridescenceMap=t[e.iridescenceMap]||null),e.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=t[e.iridescenceThicknessMap]||null),e.transmissionMap!==void 0&&(this.transmissionMap=t[e.transmissionMap]||null),e.thicknessMap!==void 0&&(this.thicknessMap=t[e.thicknessMap]||null),e.anisotropyMap!==void 0&&(this.anisotropyMap=t[e.anisotropyMap]||null),e.sheenColorMap!==void 0&&(this.sheenColorMap=t[e.sheenColorMap]||null),e.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=t[e.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,n=null;if(t!==null){let s=t.length;n=new Array(s);for(let r=0;r!==s;++r)n[r]=t[r].clone()}return this.clippingPlanes=n,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.allowOverride=e.allowOverride,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}};var ei=new O,Ql=new O,ha=new O,ua=new O,ms=class{constructor(e=new O,t=new O(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,ei)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let n=t.dot(this.direction);return n<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=ei.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(ei.copy(this.origin).addScaledVector(this.direction,t),ei.distanceToSquared(e))}distanceSqToSegment(e,t,n,s){Ql.copy(e).add(t).multiplyScalar(.5),ha.copy(t).sub(e).normalize(),ua.copy(this.origin).sub(Ql);let r=e.distanceTo(t)*.5,a=-this.direction.dot(ha),o=ua.dot(this.direction),l=-ua.dot(ha),c=ua.lengthSq(),h=Math.abs(1-a*a),d,u,f,m;if(h>0)if(d=a*l-o,u=a*o-l,m=r*h,d>=0)if(u>=-m)if(u<=m){let _=1/h;d*=_,u*=_,f=d*(d+a*u+2*o)+u*(a*d+u+2*l)+c}else u=r,d=Math.max(0,-(a*u+o)),f=-d*d+u*(u+2*l)+c;else u=-r,d=Math.max(0,-(a*u+o)),f=-d*d+u*(u+2*l)+c;else u<=-m?(d=Math.max(0,-(-a*r+o)),u=d>0?-r:Math.min(Math.max(-r,-l),r),f=-d*d+u*(u+2*l)+c):u<=m?(d=0,u=Math.min(Math.max(-r,-l),r),f=u*(u+2*l)+c):(d=Math.max(0,-(a*r+o)),u=d>0?r:Math.min(Math.max(-r,-l),r),f=-d*d+u*(u+2*l)+c);else u=a>0?-r:r,d=Math.max(0,-(a*u+o)),f=-d*d+u*(u+2*l)+c;return n&&n.copy(this.origin).addScaledVector(this.direction,d),s&&s.copy(Ql).addScaledVector(ha,u),f}intersectSphere(e,t){if(e.radius<0)return null;ei.subVectors(e.center,this.origin);let n=ei.dot(this.direction),s=ei.dot(ei)-n*n,r=e.radius*e.radius;if(s>r)return null;let a=Math.sqrt(r-s),o=n-a,l=n+a;return l<0?null:o<0?this.at(l,t):this.at(o,t)}intersectsSphere(e){return e.radius<0?!1:this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(e.normal)+e.constant)/t;return n>=0?n:null}intersectPlane(e,t){let n=this.distanceToPlane(e);return n===null?null:this.at(n,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let n,s,r,a,o,l,c=1/this.direction.x,h=1/this.direction.y,d=1/this.direction.z,u=this.origin;return c>=0?(n=(e.min.x-u.x)*c,s=(e.max.x-u.x)*c):(n=(e.max.x-u.x)*c,s=(e.min.x-u.x)*c),h>=0?(r=(e.min.y-u.y)*h,a=(e.max.y-u.y)*h):(r=(e.max.y-u.y)*h,a=(e.min.y-u.y)*h),n>a||r>s||((r>n||isNaN(n))&&(n=r),(a<s||isNaN(s))&&(s=a),d>=0?(o=(e.min.z-u.z)*d,l=(e.max.z-u.z)*d):(o=(e.max.z-u.z)*d,l=(e.min.z-u.z)*d),n>l||o>s)||((o>n||n!==n)&&(n=o),(l<s||s!==s)&&(s=l),s<0)?null:this.at(n>=0?n:s,t)}intersectsBox(e){return this.intersectBox(e,ei)!==null}intersectTriangle(e,t,n,s,r){let a=this.origin,o=this.direction,l=o.x,c=o.y,h=o.z,d=e.x-a.x,u=e.y-a.y,f=e.z-a.z,m=t.x-a.x,_=t.y-a.y,p=t.z-a.z,g=n.x-a.x,y=n.y-a.y,S=n.z-a.z,v=Math.abs(l),w=Math.abs(c),T=Math.abs(h),x,E,I,R,L,D,U,B,V,J,G,z;if(v>=w&&v>=T?(I=l,D=d,V=m,z=g,l>=0?(x=c,E=h,R=u,L=f,U=_,B=p,J=y,G=S):(x=h,E=c,R=f,L=u,U=p,B=_,J=S,G=y)):w>=T?(I=c,D=u,V=_,z=y,c>=0?(x=h,E=l,R=f,L=d,U=p,B=m,J=S,G=g):(x=l,E=h,R=d,L=f,U=m,B=p,J=g,G=S)):(I=h,D=f,V=p,z=S,h>=0?(x=l,E=c,R=d,L=u,U=m,B=_,J=g,G=y):(x=c,E=l,R=u,L=d,U=_,B=m,J=y,G=g)),I===0)return null;let q=x/I,Q=E/I,k=1/I,he=R-q*D,W=L-Q*D,H=U-q*V,ne=B-Q*V,de=J-q*z,ce=G-Q*z,se=de*ne-ce*H,Se=he*ce-W*de,qe=H*W-ne*he;if(s){if(se<0||Se<0||qe<0)return null}else if((se<0||Se<0||qe<0)&&(se>0||Se>0||qe>0))return null;let _e=se+Se+qe;if(_e===0)return null;let Ve=k*(se*D+Se*V+qe*z);return(_e>0?Ve<0:Ve>0)?null:this.at(Ve/_e,r)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},je=class extends Vn{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new ie(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new ni,this.combine=Sc,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}},Eh=new At,Ni=new ms,da=new Gn,Th=new O,fa=new O,pa=new O,ma=new O,wh=new O,Ah=new O,Rh=new O,ga=new Ee,xa=new Ee,_a=new Ee,jl=new Dt,ya=new Dt,Ch=new O,va=new O,be=class extends Ct{constructor(e=new bt,t=new je){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this.count=e.count,this}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let s=t[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(e,t){return this.getVertexAttribute("position",e,t)}getVertexAttribute(e,t,n){let s=this.geometry,r=s.attributes[e],a=s.morphAttributes[e],o=s.morphTargetsRelative;n.fromBufferAttribute(r,t);let l=this.morphTargetInfluences;if(a&&l){ya.setScalar(0);for(let c=0,h=a.length;c<h;c++){let d=l[c];d!==0&&(jl.fromBufferAttribute(a[c],t),o?ya.addScaledVector(jl,d):ya.addScaledVector(jl.sub(n),d))}n.add(ya)}return n}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,s=this.material,r=this.matrixWorld;s!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),da.copy(n.boundingSphere),da.applyMatrix4(r),Ni.copy(e.ray).recast(e.near),!(da.containsPoint(Ni.origin)===!1&&(Ni.intersectSphere(da,Th)===null||Ni.origin.distanceToSquared(Th)>(e.far-e.near)**2))&&(Eh.copy(r).invert(),Ni.copy(e.ray).applyMatrix4(Eh),!(n.boundingBox!==null&&Ni.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(e,t,Ni)))}_computeIntersections(e,t,n){let s,r=this.geometry,a=this.material,o=r.index,l=r.attributes.position,c=r.attributes.uv,h=r.attributes.uv1,d=r.attributes.normal,u=r.groups,f=r.drawRange;if(o!==null)if(Array.isArray(a))for(let m=0,_=u.length;m<_;m++){let p=u[m],g=a[p.materialIndex],y=Math.max(p.start,f.start),S=Math.min(o.count,Math.min(p.start+p.count,f.start+f.count));for(let v=y,w=S;v<w;v+=3){let T=o.getX(v),x=o.getX(v+1),E=o.getX(v+2);s=Ma(this,g,e,n,c,h,d,T,x,E),s&&(s.faceIndex=Math.floor(v/3),s.face.materialIndex=p.materialIndex,t.push(s))}}else{let m=Math.max(0,f.start),_=Math.min(o.count,f.start+f.count);for(let p=m,g=_;p<g;p+=3){let y=o.getX(p),S=o.getX(p+1),v=o.getX(p+2);s=Ma(this,a,e,n,c,h,d,y,S,v),s&&(s.faceIndex=Math.floor(p/3),t.push(s))}}else if(l!==void 0)if(Array.isArray(a))for(let m=0,_=u.length;m<_;m++){let p=u[m],g=a[p.materialIndex],y=Math.max(p.start,f.start),S=Math.min(l.count,Math.min(p.start+p.count,f.start+f.count));for(let v=y,w=S;v<w;v+=3){let T=v,x=v+1,E=v+2;s=Ma(this,g,e,n,c,h,d,T,x,E),s&&(s.faceIndex=Math.floor(v/3),s.face.materialIndex=p.materialIndex,t.push(s))}}else{let m=Math.max(0,f.start),_=Math.min(l.count,f.start+f.count);for(let p=m,g=_;p<g;p+=3){let y=p,S=p+1,v=p+2;s=Ma(this,a,e,n,c,h,d,y,S,v),s&&(s.faceIndex=Math.floor(p/3),t.push(s))}}}};function rd(i,e,t,n,s,r,a,o){let l;if(e.side===jt?l=n.intersectTriangle(a,r,s,!0,o):l=n.intersectTriangle(s,r,a,e.side===yi,o),l===null)return null;va.copy(o),va.applyMatrix4(i.matrixWorld);let c=t.ray.origin.distanceTo(va);return c<t.near||c>t.far?null:{distance:c,point:va.clone(),object:i}}function Ma(i,e,t,n,s,r,a,o,l,c){i.getVertexAttribute("position",o,fa),i.getVertexAttribute("position",l,pa),i.getVertexAttribute("position",c,ma);let h=rd(i,e,t,n,fa,pa,ma,Ch);if(h){let d=new O;ir.getBarycoord(Ch,fa,pa,ma,d),s&&(i.getVertexAttribute("uv",o,ga),i.getVertexAttribute("uv",l,xa),i.getVertexAttribute("uv",c,_a),h.uv=new Ee().addScaledVector(ga,d.x).addScaledVector(xa,d.y).addScaledVector(_a,d.z)),r&&(i.getVertexAttribute("uv1",o,ga),i.getVertexAttribute("uv1",l,xa),i.getVertexAttribute("uv1",c,_a),h.uv1=new Ee().addScaledVector(ga,d.x).addScaledVector(xa,d.y).addScaledVector(_a,d.z)),a&&(i.getVertexAttribute("normal",o,wh),i.getVertexAttribute("normal",l,Ah),i.getVertexAttribute("normal",c,Rh),h.normal=new O().addScaledVector(wh,d.x).addScaledVector(Ah,d.y).addScaledVector(Rh,d.z),h.normal.dot(n.direction)>0&&h.normal.multiplyScalar(-1));let u={a:o,b:l,c,normal:new O,materialIndex:0};ir.getNormal(fa,pa,ma,u.normal),h.face=u,h.barycoord=d}return h}var ar=class extends an{constructor(e=null,t=1,n=1,s,r,a,o,l,c=kt,h=kt,d,u){super(null,a,o,l,c,h,s,r,d,u),this.isDataTexture=!0,this.image={data:e,width:t,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Wn=class extends ot{constructor(e,t,n,s=1){super(e,t,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=s}copy(e){return super.copy(e),this.meshPerAttribute=e.meshPerAttribute,this}toJSON(){let e=super.toJSON();return e.meshPerAttribute=this.meshPerAttribute,e.isInstancedBufferAttribute=!0,e}},rs=new At,Ph=new At,Sa=[],Ih=new kn,ad=new At,Vs=new be,Ws=new Gn,Rt=class extends be{constructor(e,t,n){super(e,t),this.isInstancedMesh=!0,this.instanceMatrix=new Wn(new Float32Array(n*16),16),this.instanceColor=null,this.morphTexture=null,this.previousMorphTexture=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let s=0;s<n;s++)this.setMatrixAt(s,ad)}computeBoundingBox(){let e=this.geometry,t=this.count;this.boundingBox===null&&(this.boundingBox=new kn),e.boundingBox===null&&e.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,rs),Ih.copy(e.boundingBox).applyMatrix4(rs),this.boundingBox.union(Ih)}computeBoundingSphere(){let e=this.geometry,t=this.count;this.boundingSphere===null&&(this.boundingSphere=new Gn),e.boundingSphere===null&&e.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,rs),Ws.copy(e.boundingSphere).applyMatrix4(rs),this.boundingSphere.union(Ws)}copy(e,t){return super.copy(e,t),this.instanceMatrix.copy(e.instanceMatrix),this.morphTexture=e.morphTexture!==null?e.morphTexture.clone():null,this.instanceColor=e.instanceColor!==null?e.instanceColor.clone():null,this.count=e.count,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}getColorAt(e,t){return this.instanceColor===null?t.setRGB(1,1,1):t.fromArray(this.instanceColor.array,e*3)}getMatrixAt(e,t){return t.fromArray(this.instanceMatrix.array,e*16)}getMorphAt(e,t){let n=t.morphTargetInfluences,s=this.morphTexture.source.data.data,r=n.length+1,a=e*r+1;for(let o=0;o<n.length;o++)n[o]=s[a+o]}raycast(e,t){let n=this.matrixWorld,s=this.count;if(Vs.geometry=this.geometry,Vs.material=this.material,Vs.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Ws.copy(this.boundingSphere),Ws.applyMatrix4(n),e.ray.intersectsSphere(Ws)!==!1))for(let r=0;r<s;r++){this.getMatrixAt(r,rs),Ph.multiplyMatrices(n,rs),Vs.matrixWorld=Ph,Vs.raycast(e,Sa);for(let a=0,o=Sa.length;a<o;a++){let l=Sa[a];l.instanceId=r,l.object=this,t.push(l)}Sa.length=0}}setColorAt(e,t){return this.instanceColor===null&&(this.instanceColor=new Wn(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),t.toArray(this.instanceColor.array,e*3),this}setMatrixAt(e,t){return t.toArray(this.instanceMatrix.array,e*16),this}setMorphAt(e,t){let n=t.morphTargetInfluences,s=n.length+1;this.morphTexture===null&&(this.morphTexture=new ar(new Float32Array(s*this.count),s,this.count,wo,mn));let r=this.morphTexture.source.data.data,a=0;for(let c=0;c<n.length;c++)a+=n[c];let o=this.geometry.morphTargetsRelative?1:1-a,l=s*e;return r[l]=o,r.set(n,l+1),this}updateMorphTargets(){}dispose(){super.dispose(),this.instanceMatrix.dispose(),this.instanceColor!==null&&this.instanceColor.dispose(),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null),this.previousMorphTexture!==null&&(this.previousMorphTexture.dispose(),this.previousMorphTexture=null)}},Di=new Gn,od=new Ee(.5,.5),ba=new O,mi=class{constructor(e=new An,t=new An,n=new An,s=new An,r=new An,a=new An){this.planes=[e,t,n,s,r,a]}set(e,t,n,s,r,a){let o=this.planes;return o[0].copy(e),o[1].copy(t),o[2].copy(n),o[3].copy(s),o[4].copy(r),o[5].copy(a),this}copy(e){let t=this.planes;for(let n=0;n<6;n++)t[n].copy(e.planes[n]);return this}setFromProjectionMatrix(e,t=_n,n=!1){let s=this.planes,r=e.elements,a=r[0],o=r[1],l=r[2],c=r[3],h=r[4],d=r[5],u=r[6],f=r[7],m=r[8],_=r[9],p=r[10],g=r[11],y=r[12],S=r[13],v=r[14],w=r[15];if(s[0].setComponents(c-a,f-h,g-m,w-y).normalize(),s[1].setComponents(c+a,f+h,g+m,w+y).normalize(),s[2].setComponents(c+o,f+d,g+_,w+S).normalize(),s[3].setComponents(c-o,f-d,g-_,w-S).normalize(),n)s[4].setComponents(l,u,p,v).normalize(),s[5].setComponents(c-l,f-u,g-p,w-v).normalize();else if(s[4].setComponents(c-l,f-u,g-p,w-v).normalize(),t===_n)s[5].setComponents(c+l,f+u,g+p,w+v).normalize();else if(t===us)s[5].setComponents(l,u,p,v).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),Di.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),Di.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(Di)}intersectsSprite(e){Di.center.set(0,0,0);let t=od.distanceTo(e.center);return Di.radius=.7071067811865476+t,Di.applyMatrix4(e.matrixWorld),this.intersectsSphere(Di)}intersectsSphere(e){let t=this.planes,n=e.center,s=-e.radius;for(let r=0;r<6;r++)if(t[r].distanceToPoint(n)<s)return!1;return!0}intersectsBox(e){let t=this.planes;for(let n=0;n<6;n++){let s=t[n];if(ba.x=s.normal.x>0?e.max.x:e.min.x,ba.y=s.normal.y>0?e.max.y:e.min.y,ba.z=s.normal.z>0?e.max.z:e.min.z,s.distanceToPoint(ba)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let n=0;n<6;n++)if(t[n].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},Lh=new At,Za=class i{constructor(){this.coordinateSystem=_n,this._frustums=[],this._count=0}setFromArrayCamera(e){let t=e.cameras,n=this._frustums;for(let s=0;s<t.length;s++){let r=t[s];Lh.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),n[s]===void 0&&(n[s]=new mi),n[s].setFromProjectionMatrix(Lh,r.coordinateSystem,r.reversedDepth)}return this._count=t.length,this}getFrustum(e){return this._frustums[e]}intersectsObject(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsObject(e))return!0;return!1}intersectsSprite(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSprite(e))return!0;return!1}intersectsSphere(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSphere(e))return!0;return!1}intersectsBox(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsBox(e))return!0;return!1}containsPoint(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].containsPoint(e))return!0;return!1}copy(e){this.coordinateSystem=e.coordinateSystem;let t=this._frustums,n=e._frustums;for(let s=0;s<e._count;s++)t[s]===void 0&&(t[s]=new mi),t[s].copy(n[s]);return this._count=e._count,this}clone(){return new i().copy(this)}};var Ka=class extends Vn{constructor(e){super(),this.isLineBasicMaterial=!0,this.type="LineBasicMaterial",this.color=new ie(16777215),this.map=null,this.linewidth=1,this.linecap="round",this.linejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.linewidth=e.linewidth,this.linecap=e.linecap,this.linejoin=e.linejoin,this.fog=e.fog,this}},Ja=new O,Qa=new O,Nh=new At,Xs=new ms,Ea=new Gn,ec=new O,Dh=new O,ja=class extends Ct{constructor(e=new bt,t=new Ka){super(),this.isLine=!0,this.type="Line",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}computeLineDistances(){let e=this.geometry;if(e.index===null){let t=e.attributes.position,n=[0];for(let s=1,r=t.count;s<r;s++)Ja.fromBufferAttribute(t,s-1),Qa.fromBufferAttribute(t,s),n[s]=n[s-1],n[s]+=Ja.distanceTo(Qa);e.setAttribute("lineDistance",new ut(n,1))}else Je("Line.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,s=this.matrixWorld,r=e.params.Line.threshold,a=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),Ea.copy(n.boundingSphere),Ea.applyMatrix4(s),Ea.radius+=r,e.ray.intersectsSphere(Ea)===!1)return;Nh.copy(s).invert(),Xs.copy(e.ray).applyMatrix4(Nh);let o=r/s.getMaxScaleOnAxis(),l=o*o,c=this.isLineSegments?2:1,h=n.index,u=n.attributes.position;if(h!==null){let f=Math.max(0,a.start),m=Math.min(h.count,a.start+a.count);for(let _=f,p=m-1;_<p;_+=c){let g=h.getX(_),y=h.getX(_+1),S=Ta(this,e,Xs,l,g,y,_);S&&t.push(S)}if(this.isLineLoop){let _=h.getX(m-1),p=h.getX(f),g=Ta(this,e,Xs,l,_,p,m-1);g&&t.push(g)}}else{let f=Math.max(0,a.start),m=Math.min(u.count,a.start+a.count);for(let _=f,p=m-1;_<p;_+=c){let g=Ta(this,e,Xs,l,_,_+1,_);g&&t.push(g)}if(this.isLineLoop){let _=Ta(this,e,Xs,l,m-1,f,m-1);_&&t.push(_)}}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let s=t[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}};function Ta(i,e,t,n,s,r,a){let o=i.geometry.attributes.position;if(Ja.fromBufferAttribute(o,s),Qa.fromBufferAttribute(o,r),t.distanceSqToSegment(Ja,Qa,ec,Dh)>n)return;ec.applyMatrix4(i.matrixWorld);let c=e.ray.origin.distanceTo(ec);if(!(c<e.near||c>e.far))return{distance:c,point:Dh.clone().applyMatrix4(i.matrixWorld),index:a,face:null,faceIndex:null,barycoord:null,object:i}}var Uh=new O,Oh=new O,or=class extends ja{constructor(e,t){super(e,t),this.isLineSegments=!0,this.type="LineSegments"}computeLineDistances(){let e=this.geometry;if(e.index===null){let t=e.attributes.position,n=[];for(let s=0,r=t.count;s<r;s+=2)Uh.fromBufferAttribute(t,s),Oh.fromBufferAttribute(t,s+1),n[s]=s===0?0:n[s-1],n[s+1]=n[s]+Uh.distanceTo(Oh);e.setAttribute("lineDistance",new ut(n,1))}else Je("LineSegments.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}};var gs=class extends Vn{constructor(e){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new ie(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.alphaMap=e.alphaMap,this.size=e.size,this.sizeAttenuation=e.sizeAttenuation,this.fog=e.fog,this}},Fh=new At,cc=new ms,wa=new Gn,Aa=new O,lr=class extends Ct{constructor(e=new bt,t=new gs){super(),this.isPoints=!0,this.type="Points",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,s=this.matrixWorld,r=e.params.Points.threshold,a=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),wa.copy(n.boundingSphere),wa.applyMatrix4(s),wa.radius+=r,e.ray.intersectsSphere(wa)===!1)return;Fh.copy(s).invert(),cc.copy(e.ray).applyMatrix4(Fh);let o=r/s.getMaxScaleOnAxis(),l=o*o,c=n.index,d=n.attributes.position;if(c!==null){let u=Math.max(0,a.start),f=Math.min(c.count,a.start+a.count);for(let m=u,_=f;m<_;m++){let p=c.getX(m);Aa.fromBufferAttribute(d,p),Bh(Aa,p,l,s,e,t,this)}}else{let u=Math.max(0,a.start),f=Math.min(d.count,a.start+a.count);for(let m=u,_=f;m<_;m++)Aa.fromBufferAttribute(d,m),Bh(Aa,m,l,s,e,t,this)}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let s=t[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}};function Bh(i,e,t,n,s,r,a){let o=cc.distanceSqToPoint(i);if(o<t){let l=new O;cc.closestPointToPoint(i,l),l.applyMatrix4(n);let c=s.ray.origin.distanceTo(l);if(c<s.near||c>s.far)return;r.push({distance:c,distanceToRay:Math.sqrt(o),point:l,index:e,face:null,faceIndex:null,barycoord:null,object:a})}}var cr=class extends an{constructor(e=[],t=ri,n,s,r,a,o,l,c,h){super(e,t,n,s,r,a,o,l,c,h),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}},Lt=class extends an{constructor(e,t,n,s,r,a,o,l,c){super(e,t,n,s,r,a,o,l,c),this.isCanvasTexture=!0,this.needsUpdate=!0}};var ii=class extends an{constructor(e,t,n=Cn,s,r,a,o=kt,l=kt,c,h=Hn,d=1){if(h!==Hn&&h!==qn)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let u={width:e,height:t,depth:d};super(u,s,r,a,o,l,h,n,c),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.source=new fs(Object.assign({},e.image)),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return t.compareFunction=this.compareFunction,t}},hr=class extends ii{constructor(e,t=Cn,n=ri,s,r,a=kt,o=kt,l,c=Hn){let h={width:e,height:e,depth:1},d=[h,h,h,h,h,h];super(e,e,t,n,s,r,a,o,l,c),this.image=d,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(e){this.image=e}},ur=class extends an{constructor(e=null){super(),this.sourceTexture=e,this.isExternalTexture=!0}copy(e){return super.copy(e),this.sourceTexture=e.sourceTexture,this}},Ge=class i extends bt{constructor(e=1,t=1,n=1,s=1,r=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:n,widthSegments:s,heightSegments:r,depthSegments:a};let o=this;s=Math.floor(s),r=Math.floor(r),a=Math.floor(a);let l=[],c=[],h=[],d=[],u=0,f=0;m("z","y","x",-1,-1,n,t,e,a,r,0),m("z","y","x",1,-1,n,t,-e,a,r,1),m("x","z","y",1,1,e,n,t,s,a,2),m("x","z","y",1,-1,e,n,-t,s,a,3),m("x","y","z",1,-1,e,t,n,s,r,4),m("x","y","z",-1,-1,e,t,-n,s,r,5),this.setIndex(l),this.setAttribute("position",new ut(c,3)),this.setAttribute("normal",new ut(h,3)),this.setAttribute("uv",new ut(d,2));function m(_,p,g,y,S,v,w,T,x,E,I){let R=v/x,L=w/E,D=v/2,U=w/2,B=T/2,V=x+1,J=E+1,G=0,z=0,q=new O;for(let Q=0;Q<J;Q++){let k=Q*L-U;for(let he=0;he<V;he++){let W=he*R-D;q[_]=W*y,q[p]=k*S,q[g]=B,c.push(q.x,q.y,q.z),q[_]=0,q[p]=0,q[g]=T>0?1:-1,h.push(q.x,q.y,q.z),d.push(he/x),d.push(1-Q/E),G+=1}}for(let Q=0;Q<E;Q++)for(let k=0;k<x;k++){let he=u+k+V*Q,W=u+k+V*(Q+1),H=u+(k+1)+V*(Q+1),ne=u+(k+1)+V*Q;l.push(he,W,ne),l.push(W,H,ne),z+=6}o.addGroup(f,z,I),f+=z,u+=G}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}};var dr=class i extends bt{constructor(e=1,t=32,n=0,s=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:e,segments:t,thetaStart:n,thetaLength:s},t=Math.max(3,t);let r=[],a=[],o=[],l=[],c=new O,h=new Ee;a.push(0,0,0),o.push(0,0,1),l.push(.5,.5);for(let d=0,u=3;d<=t;d++,u+=3){let f=n+d/t*s;c.x=e*Math.cos(f),c.y=e*Math.sin(f),a.push(c.x,c.y,c.z),o.push(0,0,1),h.x=(a[u]/e+1)/2,h.y=(a[u+1]/e+1)/2,l.push(h.x,h.y)}for(let d=1;d<=t;d++)r.push(d,d+1,0);this.setIndex(r),this.setAttribute("position",new ut(a,3)),this.setAttribute("normal",new ut(o,3)),this.setAttribute("uv",new ut(l,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.segments,e.thetaStart,e.thetaLength)}},Ke=class i extends bt{constructor(e=1,t=1,n=1,s=32,r=1,a=!1,o=0,l=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:e,radiusBottom:t,height:n,radialSegments:s,heightSegments:r,openEnded:a,thetaStart:o,thetaLength:l};let c=this;s=Math.floor(s),r=Math.floor(r);let h=[],d=[],u=[],f=[],m=0,_=[],p=n/2,g=0;y(),a===!1&&(e>0&&S(!0),t>0&&S(!1)),this.setIndex(h),this.setAttribute("position",new ut(d,3)),this.setAttribute("normal",new ut(u,3)),this.setAttribute("uv",new ut(f,2));function y(){let v=new O,w=new O,T=0,x=(t-e)/n;for(let E=0;E<=r;E++){let I=[],R=E/r,L=R*(t-e)+e;for(let D=0;D<=s;D++){let U=D/s,B=U*l+o,V=Math.sin(B),J=Math.cos(B);w.x=L*V,w.y=-R*n+p,w.z=L*J,d.push(w.x,w.y,w.z),v.set(V,x,J).normalize(),u.push(v.x,v.y,v.z),f.push(U,1-R),I.push(m++)}_.push(I)}for(let E=0;E<s;E++)for(let I=0;I<r;I++){let R=_[I][E],L=_[I+1][E],D=_[I+1][E+1],U=_[I][E+1];(e>0||I!==0)&&(h.push(R,L,U),T+=3),(t>0||I!==r-1)&&(h.push(L,D,U),T+=3)}c.addGroup(g,T,0),g+=T}function S(v){let w=m,T=new Ee,x=new O,E=0,I=v===!0?e:t,R=v===!0?1:-1;for(let D=1;D<=s;D++)d.push(0,p*R,0),u.push(0,R,0),f.push(.5,.5),m++;let L=m;for(let D=0;D<=s;D++){let B=D/s*l+o,V=Math.cos(B),J=Math.sin(B);x.x=I*J,x.y=p*R,x.z=I*V,d.push(x.x,x.y,x.z),u.push(0,R,0),T.x=V*.5+.5,T.y=J*.5*R+.5,f.push(T.x,T.y),m++}for(let D=0;D<s;D++){let U=w+D,B=L+D;v===!0?h.push(B,B+1,U):h.push(B+1,B,U),E+=3}c.addGroup(g,E,v===!0?1:2),g+=E}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radiusTop,e.radiusBottom,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}},Ui=class i extends Ke{constructor(e=1,t=1,n=32,s=1,r=!1,a=0,o=Math.PI*2){super(0,e,t,n,s,r,a,o),this.type="ConeGeometry",this.parameters={radius:e,height:t,radialSegments:n,heightSegments:s,openEnded:r,thetaStart:a,thetaLength:o}}static fromJSON(e){return new i(e.radius,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}},eo=class i extends bt{constructor(e=[],t=[],n=1,s=0){super(),this.type="PolyhedronGeometry",this.parameters={vertices:e,indices:t,radius:n,detail:s};let r=[],a=[];o(s),c(n),h(),this.setAttribute("position",new ut(r,3)),this.setAttribute("normal",new ut(r.slice(),3)),this.setAttribute("uv",new ut(a,2)),s===0?this.computeVertexNormals():this.normalizeNormals();function o(y){let S=new O,v=new O,w=new O;for(let T=0;T<t.length;T+=3)f(t[T+0],S),f(t[T+1],v),f(t[T+2],w),l(S,v,w,y)}function l(y,S,v,w){let T=w+1,x=[];for(let E=0;E<=T;E++){x[E]=[];let I=y.clone().lerp(v,E/T),R=S.clone().lerp(v,E/T),L=T-E;for(let D=0;D<=L;D++)D===0&&E===T?x[E][D]=I:x[E][D]=I.clone().lerp(R,D/L)}for(let E=0;E<T;E++)for(let I=0;I<2*(T-E)-1;I++){let R=Math.floor(I/2);I%2===0?(u(x[E][R+1]),u(x[E+1][R]),u(x[E][R])):(u(x[E][R+1]),u(x[E+1][R+1]),u(x[E+1][R]))}}function c(y){let S=new O;for(let v=0;v<r.length;v+=3)S.x=r[v+0],S.y=r[v+1],S.z=r[v+2],S.normalize().multiplyScalar(y),r[v+0]=S.x,r[v+1]=S.y,r[v+2]=S.z}function h(){let y=new O;for(let S=0;S<r.length;S+=3){y.x=r[S+0],y.y=r[S+1],y.z=r[S+2];let v=p(y)/2/Math.PI+.5,w=g(y)/Math.PI+.5;a.push(v,1-w)}m(),d()}function d(){for(let y=0;y<a.length;y+=6){let S=a[y+0],v=a[y+2],w=a[y+4],T=Math.max(S,v,w),x=Math.min(S,v,w);T>.9&&x<.1&&(S<.2&&(a[y+0]+=1),v<.2&&(a[y+2]+=1),w<.2&&(a[y+4]+=1))}}function u(y){r.push(y.x,y.y,y.z)}function f(y,S){let v=y*3;S.x=e[v+0],S.y=e[v+1],S.z=e[v+2]}function m(){let y=new O,S=new O,v=new O,w=new O,T=new Ee,x=new Ee,E=new Ee;for(let I=0,R=0;I<r.length;I+=9,R+=6){y.set(r[I+0],r[I+1],r[I+2]),S.set(r[I+3],r[I+4],r[I+5]),v.set(r[I+6],r[I+7],r[I+8]),T.set(a[R+0],a[R+1]),x.set(a[R+2],a[R+3]),E.set(a[R+4],a[R+5]),w.copy(y).add(S).add(v).divideScalar(3);let L=p(w);_(T,R+0,y,L),_(x,R+2,S,L),_(E,R+4,v,L)}}function _(y,S,v,w){w<0&&y.x===1&&(a[S]=y.x-1),v.x===0&&v.z===0&&(a[S]=w/2/Math.PI+.5)}function p(y){return Math.atan2(y.z,-y.x)}function g(y){return Math.atan2(-y.y,Math.sqrt(y.x*y.x+y.z*y.z))}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.vertices,e.indices,e.radius,e.detail)}};var fn=class{constructor(){this.type="Curve",this.arcLengthDivisions=200,this.needsUpdate=!1,this.cacheArcLengths=null}getPoint(){Je("Curve: .getPoint() not implemented.")}getPointAt(e,t){let n=this.getUtoTmapping(e);return this.getPoint(n,t)}getPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return t}getSpacedPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPointAt(n/e));return t}getLength(){let e=this.getLengths();return e[e.length-1]}getLengths(e=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===e+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let t=[],n,s=this.getPoint(0),r=0;t.push(0);for(let a=1;a<=e;a++)n=this.getPoint(a/e),r+=n.distanceTo(s),t.push(r),s=n;return this.cacheArcLengths=t,t}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(e,t=null){let n=this.getLengths(),s=0,r=n.length,a;t?a=t:a=e*n[r-1];let o=0,l=r-1,c;for(;o<=l;)if(s=Math.floor(o+(l-o)/2),c=n[s]-a,c<0)o=s+1;else if(c>0)l=s-1;else{l=s;break}if(s=l,n[s]===a)return s/(r-1);let h=n[s],u=n[s+1]-h,f=(a-h)/u;return(s+f)/(r-1)}getTangent(e,t){let s=e-1e-4,r=e+1e-4;s<0&&(s=0),r>1&&(r=1);let a=this.getPoint(s),o=this.getPoint(r),l=t||(a.isVector2?new Ee:new O);return l.copy(o).sub(a).normalize(),l}getTangentAt(e,t){let n=this.getUtoTmapping(e);return this.getTangent(n,t)}computeFrenetFrames(e,t=!1){let n=new O,s=[],r=[],a=[],o=new O,l=new At;for(let f=0;f<=e;f++){let m=f/e;s[f]=this.getTangentAt(m,new O)}r[0]=new O,a[0]=new O;let c=Number.MAX_VALUE,h=Math.abs(s[0].x),d=Math.abs(s[0].y),u=Math.abs(s[0].z);h<=c&&(c=h,n.set(1,0,0)),d<=c&&(c=d,n.set(0,1,0)),u<=c&&n.set(0,0,1),o.crossVectors(s[0],n).normalize(),r[0].crossVectors(s[0],o),a[0].crossVectors(s[0],r[0]);for(let f=1;f<=e;f++){if(r[f]=r[f-1].clone(),a[f]=a[f-1].clone(),o.crossVectors(s[f-1],s[f]),o.length()>Number.EPSILON){o.normalize();let m=Math.acos(mt(s[f-1].dot(s[f]),-1,1));r[f].applyMatrix4(l.makeRotationAxis(o,m))}a[f].crossVectors(s[f],r[f])}if(t===!0){let f=Math.acos(mt(r[0].dot(r[e]),-1,1));f/=e,s[0].dot(o.crossVectors(r[0],r[e]))>0&&(f=-f);for(let m=1;m<=e;m++)r[m].applyMatrix4(l.makeRotationAxis(s[m],f*m)),a[m].crossVectors(s[m],r[m])}return{tangents:s,normals:r,binormals:a}}clone(){return new this.constructor().copy(this)}copy(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}toJSON(){let e={metadata:{version:4.7,type:"Curve",generator:"Curve.toJSON"}};return e.arcLengthDivisions=this.arcLengthDivisions,e.type=this.type,e}fromJSON(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}},xs=class extends fn{constructor(e=0,t=0,n=1,s=1,r=0,a=Math.PI*2,o=!1,l=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=e,this.aY=t,this.xRadius=n,this.yRadius=s,this.aStartAngle=r,this.aEndAngle=a,this.aClockwise=o,this.aRotation=l}getPoint(e,t=new Ee){let n=t,s=Math.PI*2,r=this.aEndAngle-this.aStartAngle,a=Math.abs(r)<Number.EPSILON;for(;r<0;)r+=s;for(;r>s;)r-=s;r<Number.EPSILON&&(a?r=0:r=s),this.aClockwise===!0&&!a&&(r===s?r=-s:r=r-s);let o=this.aStartAngle+e*r,l=this.aX+this.xRadius*Math.cos(o),c=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let h=Math.cos(this.aRotation),d=Math.sin(this.aRotation),u=l-this.aX,f=c-this.aY;l=u*h-f*d+this.aX,c=u*d+f*h+this.aY}return n.set(l,c)}copy(e){return super.copy(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}toJSON(){let e=super.toJSON();return e.aX=this.aX,e.aY=this.aY,e.xRadius=this.xRadius,e.yRadius=this.yRadius,e.aStartAngle=this.aStartAngle,e.aEndAngle=this.aEndAngle,e.aClockwise=this.aClockwise,e.aRotation=this.aRotation,e}fromJSON(e){return super.fromJSON(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}},to=class extends xs{constructor(e,t,n,s,r,a){super(e,t,n,n,s,r,a),this.isArcCurve=!0,this.type="ArcCurve"}};function Bc(){let i=0,e=0,t=0,n=0;function s(r,a,o,l){i=r,e=o,t=-3*r+3*a-2*o-l,n=2*r-2*a+o+l}return{initCatmullRom:function(r,a,o,l,c){s(a,o,c*(o-r),c*(l-a))},initNonuniformCatmullRom:function(r,a,o,l,c,h,d){let u=(a-r)/c-(o-r)/(c+h)+(o-a)/h,f=(o-a)/h-(l-a)/(h+d)+(l-o)/d;u*=h,f*=h,s(a,o,u,f)},calc:function(r){let a=r*r,o=a*r;return i+e*r+t*a+n*o}}}var Hh=new O,zh=new O,tc=new Bc,nc=new Bc,ic=new Bc,no=class extends fn{constructor(e=[],t=!1,n="centripetal",s=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=e,this.closed=t,this.curveType=n,this.tension=s}getPoint(e,t=new O){let n=t,s=this.points,r=s.length,a=(r-(this.closed?0:1))*e,o=Math.floor(a),l=a-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/r)+1)*r:l===0&&o===r-1&&(o=r-2,l=1);let c,h;this.closed||o>0?c=s[(o-1)%r]:(zh.subVectors(s[0],s[1]).add(s[0]),c=zh);let d=s[o%r],u=s[(o+1)%r];if(this.closed||o+2<r?h=s[(o+2)%r]:(Hh.subVectors(s[r-1],s[r-2]).add(s[r-1]),h=Hh),this.curveType==="centripetal"||this.curveType==="chordal"){let f=this.curveType==="chordal"?.5:.25,m=Math.pow(c.distanceToSquared(d),f),_=Math.pow(d.distanceToSquared(u),f),p=Math.pow(u.distanceToSquared(h),f);_<1e-4&&(_=1),m<1e-4&&(m=_),p<1e-4&&(p=_),tc.initNonuniformCatmullRom(c.x,d.x,u.x,h.x,m,_,p),nc.initNonuniformCatmullRom(c.y,d.y,u.y,h.y,m,_,p),ic.initNonuniformCatmullRom(c.z,d.z,u.z,h.z,m,_,p)}else this.curveType==="catmullrom"&&(tc.initCatmullRom(c.x,d.x,u.x,h.x,this.tension),nc.initCatmullRom(c.y,d.y,u.y,h.y,this.tension),ic.initCatmullRom(c.z,d.z,u.z,h.z,this.tension));return n.set(tc.calc(l),nc.calc(l),ic.calc(l)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(s.clone())}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let s=this.points[t];e.points.push(s.toArray())}return e.closed=this.closed,e.curveType=this.curveType,e.tension=this.tension,e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(new O().fromArray(s))}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}};function kh(i,e,t,n,s){let r=(n-e)*.5,a=(s-t)*.5,o=i*i,l=i*o;return(2*t-2*n+r+a)*l+(-3*t+3*n-2*r-a)*o+r*i+t}function ld(i,e){let t=1-i;return t*t*e}function cd(i,e){return 2*(1-i)*i*e}function hd(i,e){return i*i*e}function qs(i,e,t,n){return ld(i,e)+cd(i,t)+hd(i,n)}function ud(i,e){let t=1-i;return t*t*t*e}function dd(i,e){let t=1-i;return 3*t*t*i*e}function fd(i,e){return 3*(1-i)*i*i*e}function pd(i,e){return i*i*i*e}function $s(i,e,t,n,s){return ud(i,e)+dd(i,t)+fd(i,n)+pd(i,s)}var fr=class extends fn{constructor(e=new Ee,t=new Ee,n=new Ee,s=new Ee){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=e,this.v1=t,this.v2=n,this.v3=s}getPoint(e,t=new Ee){let n=t,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set($s(e,s.x,r.x,a.x,o.x),$s(e,s.y,r.y,a.y,o.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},io=class extends fn{constructor(e=new O,t=new O,n=new O,s=new O){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=e,this.v1=t,this.v2=n,this.v3=s}getPoint(e,t=new O){let n=t,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set($s(e,s.x,r.x,a.x,o.x),$s(e,s.y,r.y,a.y,o.y),$s(e,s.z,r.z,a.z,o.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},pr=class extends fn{constructor(e=new Ee,t=new Ee){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=e,this.v2=t}getPoint(e,t=new Ee){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new Ee){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},so=class extends fn{constructor(e=new O,t=new O){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=e,this.v2=t}getPoint(e,t=new O){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new O){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},mr=class extends fn{constructor(e=new Ee,t=new Ee,n=new Ee){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new Ee){let n=t,s=this.v0,r=this.v1,a=this.v2;return n.set(qs(e,s.x,r.x,a.x),qs(e,s.y,r.y,a.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},ro=class extends fn{constructor(e=new O,t=new O,n=new O){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new O){let n=t,s=this.v0,r=this.v1,a=this.v2;return n.set(qs(e,s.x,r.x,a.x),qs(e,s.y,r.y,a.y),qs(e,s.z,r.z,a.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},gr=class extends fn{constructor(e=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=e}getPoint(e,t=new Ee){let n=t,s=this.points,r=(s.length-1)*e,a=Math.floor(r),o=r-a,l=s[a===0?a:a-1],c=s[a],h=s[a>s.length-2?s.length-1:a+1],d=s[a>s.length-3?s.length-1:a+2];return n.set(kh(o,l.x,c.x,h.x,d.x),kh(o,l.y,c.y,h.y,d.y)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(s.clone())}return this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let s=this.points[t];e.points.push(s.toArray())}return e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(new Ee().fromArray(s))}return this}},Gh=Object.freeze({__proto__:null,ArcCurve:to,CatmullRomCurve3:no,CubicBezierCurve:fr,CubicBezierCurve3:io,EllipseCurve:xs,LineCurve:pr,LineCurve3:so,QuadraticBezierCurve:mr,QuadraticBezierCurve3:ro,SplineCurve:gr}),ao=class extends fn{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1,this.cacheLengths=null}add(e){this.curves.push(e)}closePath(){let e=this.curves[0].getPoint(0),t=this.curves[this.curves.length-1].getPoint(1);if(!e.equals(t)){let n=e.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new Gh[n](t,e))}return this}getPoint(e,t){let n=e*this.getLength(),s=this.getCurveLengths(),r=0;for(;r<s.length;){if(s[r]>=n){let a=s[r]-n,o=this.curves[r],l=o.getLength(),c=l===0?0:1-a/l;return o.getPointAt(c,t)}r++}return null}getLength(){let e=this.getCurveLengths();return e[e.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let e=[],t=0;for(let n=0,s=this.curves.length;n<s;n++)t+=this.curves[n].getLength(),e.push(t);return this.cacheLengths=e,e}getSpacedPoints(e=40){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return this.autoClose&&t.push(t[0]),t}getPoints(e=12){let t=[],n;for(let s=0,r=this.curves;s<r.length;s++){let a=r[s],o=a.isEllipseCurve?e*2:a.isLineCurve||a.isLineCurve3?1:a.isSplineCurve?e*a.points.length:e,l=a.getPoints(o);for(let c=0;c<l.length;c++){let h=l[c];n&&n.equals(h)||(t.push(h),n=h)}}return this.autoClose&&t.length>1&&!t[t.length-1].equals(t[0])&&t.push(t[0]),t}copy(e){super.copy(e),this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let s=e.curves[t];this.curves.push(s.clone())}return this.autoClose=e.autoClose,this.cacheLengths=null,this}toJSON(){let e=super.toJSON();e.autoClose=this.autoClose,e.curves=[];for(let t=0,n=this.curves.length;t<n;t++){let s=this.curves[t];e.curves.push(s.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.autoClose=e.autoClose,this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let s=e.curves[t];this.curves.push(new Gh[s.type]().fromJSON(s))}return this.cacheLengths=null,this}},xr=class extends ao{constructor(e){super(),this.type="Path",this.currentPoint=new Ee,e&&this.setFromPoints(e)}setFromPoints(e){this.moveTo(e[0].x,e[0].y);for(let t=1,n=e.length;t<n;t++)this.lineTo(e[t].x,e[t].y);return this}moveTo(e,t){return this.currentPoint.set(e,t),this}lineTo(e,t){let n=new pr(this.currentPoint.clone(),new Ee(e,t));return this.curves.push(n),this.currentPoint.set(e,t),this}quadraticCurveTo(e,t,n,s){let r=new mr(this.currentPoint.clone(),new Ee(e,t),new Ee(n,s));return this.curves.push(r),this.currentPoint.set(n,s),this}bezierCurveTo(e,t,n,s,r,a){let o=new fr(this.currentPoint.clone(),new Ee(e,t),new Ee(n,s),new Ee(r,a));return this.curves.push(o),this.currentPoint.set(r,a),this}splineThru(e){let t=[this.currentPoint.clone()].concat(e),n=new gr(t);return this.curves.push(n),this.currentPoint.copy(e[e.length-1]),this}arc(e,t,n,s,r,a){let o=this.currentPoint.x,l=this.currentPoint.y;return this.absarc(e+o,t+l,n,s,r,a),this}absarc(e,t,n,s,r,a){return this.absellipse(e,t,n,n,s,r,a),this}ellipse(e,t,n,s,r,a,o,l){let c=this.currentPoint.x,h=this.currentPoint.y;return this.absellipse(e+c,t+h,n,s,r,a,o,l),this}absellipse(e,t,n,s,r,a,o,l){let c=new xs(e,t,n,s,r,a,o,l);if(this.curves.length>0){let d=c.getPoint(0);d.equals(this.currentPoint)||this.lineTo(d.x,d.y)}this.curves.push(c);let h=c.getPoint(1);return this.currentPoint.copy(h),this}copy(e){return super.copy(e),this.currentPoint.copy(e.currentPoint),this}toJSON(){let e=super.toJSON();return e.currentPoint=this.currentPoint.toArray(),e}fromJSON(e){return super.fromJSON(e),this.currentPoint.fromArray(e.currentPoint),this}},_s=class extends xr{constructor(e){super(e),this.uuid=Es(),this.type="Shape",this.holes=[]}getPointsHoles(e){let t=[];for(let n=0,s=this.holes.length;n<s;n++)t[n]=this.holes[n].getPoints(e);return t}extractPoints(e){return{shape:this.getPoints(e),holes:this.getPointsHoles(e)}}copy(e){super.copy(e),this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let s=e.holes[t];this.holes.push(s.clone())}return this}toJSON(){let e=super.toJSON();e.uuid=this.uuid,e.holes=[];for(let t=0,n=this.holes.length;t<n;t++){let s=this.holes[t];e.holes.push(s.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.uuid=e.uuid,this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let s=e.holes[t];this.holes.push(new xr().fromJSON(s))}return this}};function md(i,e,t=2){let n=e&&e.length,s=n?e[0]*t:i.length,r=Ou(i,0,s,t,!0),a=[];if(!r||r.next===r.prev)return a;let o,l,c;if(n&&(r=vd(i,e,r,t)),i.length>80*t){o=i[0],l=i[1];let h=o,d=l;for(let u=t;u<s;u+=t){let f=i[u],m=i[u+1];f<o&&(o=f),m<l&&(l=m),f>h&&(h=f),m>d&&(d=m)}c=Math.max(h-o,d-l),c=c!==0?32767/c:0}return _r(r,a,t,o,l,c,0),a}function Ou(i,e,t,n,s){let r;if(s===Id(i,e,t,n)>0)for(let a=e;a<t;a+=n)r=Vh(a/n|0,i[a],i[a+1],r);else for(let a=t-n;a>=e;a-=n)r=Vh(a/n|0,i[a],i[a+1],r);return r&&ys(r,r.next)&&(vr(r),r=r.next),r}function Oi(i,e){if(!i)return i;e||(e=i);let t=i,n;do if(n=!1,!t.steiner&&(ys(t,t.next)||zt(t.prev,t,t.next)===0)){if(vr(t),t=e=t.prev,t===t.next)break;n=!0}else t=t.next;while(n||t!==e);return e}function _r(i,e,t,n,s,r,a){if(!i)return;!a&&r&&Td(i,n,s,r);let o=i;for(;i.prev!==i.next;){let l=i.prev,c=i.next;if(r?xd(i,n,s,r):gd(i)){e.push(l.i,i.i,c.i),vr(i),i=c.next,o=c.next;continue}if(i=c,i===o){a?a===1?(i=_d(Oi(i),e),_r(i,e,t,n,s,r,2)):a===2&&yd(i,e,t,n,s,r):_r(Oi(i),e,t,n,s,r,1);break}}}function gd(i){let e=i.prev,t=i,n=i.next;if(zt(e,t,n)>=0)return!1;let s=e.x,r=t.x,a=n.x,o=e.y,l=t.y,c=n.y,h=Math.min(s,r,a),d=Math.min(o,l,c),u=Math.max(s,r,a),f=Math.max(o,l,c),m=n.next;for(;m!==e;){if(m.x>=h&&m.x<=u&&m.y>=d&&m.y<=f&&Ys(s,o,r,l,a,c,m.x,m.y)&&zt(m.prev,m,m.next)>=0)return!1;m=m.next}return!0}function xd(i,e,t,n){let s=i.prev,r=i,a=i.next;if(zt(s,r,a)>=0)return!1;let o=s.x,l=r.x,c=a.x,h=s.y,d=r.y,u=a.y,f=Math.min(o,l,c),m=Math.min(h,d,u),_=Math.max(o,l,c),p=Math.max(h,d,u),g=hc(f,m,e,t,n),y=hc(_,p,e,t,n),S=i.prevZ,v=i.nextZ;for(;S&&S.z>=g&&v&&v.z<=y;){if(S.x>=f&&S.x<=_&&S.y>=m&&S.y<=p&&S!==s&&S!==a&&Ys(o,h,l,d,c,u,S.x,S.y)&&zt(S.prev,S,S.next)>=0||(S=S.prevZ,v.x>=f&&v.x<=_&&v.y>=m&&v.y<=p&&v!==s&&v!==a&&Ys(o,h,l,d,c,u,v.x,v.y)&&zt(v.prev,v,v.next)>=0))return!1;v=v.nextZ}for(;S&&S.z>=g;){if(S.x>=f&&S.x<=_&&S.y>=m&&S.y<=p&&S!==s&&S!==a&&Ys(o,h,l,d,c,u,S.x,S.y)&&zt(S.prev,S,S.next)>=0)return!1;S=S.prevZ}for(;v&&v.z<=y;){if(v.x>=f&&v.x<=_&&v.y>=m&&v.y<=p&&v!==s&&v!==a&&Ys(o,h,l,d,c,u,v.x,v.y)&&zt(v.prev,v,v.next)>=0)return!1;v=v.nextZ}return!0}function _d(i,e){let t=i;do{let n=t.prev,s=t.next.next;!ys(n,s)&&Bu(n,t,t.next,s)&&yr(n,s)&&yr(s,n)&&(e.push(n.i,t.i,s.i),vr(t),vr(t.next),t=i=s),t=t.next}while(t!==i);return Oi(t)}function yd(i,e,t,n,s,r){let a=i;do{let o=a.next.next;for(;o!==a.prev;){if(a.i!==o.i&&Rd(a,o)){let l=Hu(a,o);a=Oi(a,a.next),l=Oi(l,l.next),_r(a,e,t,n,s,r,0),_r(l,e,t,n,s,r,0);return}o=o.next}a=a.next}while(a!==i)}function vd(i,e,t,n){let s=[];for(let r=0,a=e.length;r<a;r++){let o=e[r]*n,l=r<a-1?e[r+1]*n:i.length,c=Ou(i,o,l,n,!1);c===c.next&&(c.steiner=!0),s.push(Ad(c))}s.sort(Md);for(let r=0;r<s.length;r++)t=Sd(s[r],t);return t}function Md(i,e){let t=i.x-e.x;if(t===0&&(t=i.y-e.y,t===0)){let n=(i.next.y-i.y)/(i.next.x-i.x),s=(e.next.y-e.y)/(e.next.x-e.x);t=n-s}return t}function Sd(i,e){let t=bd(i,e);if(!t)return e;let n=Hu(t,i);return Oi(n,n.next),Oi(t,t.next)}function bd(i,e){let t=e,n=i.x,s=i.y,r=-1/0,a;if(ys(i,t))return t;do{if(ys(i,t.next))return t.next;if(s<=t.y&&s>=t.next.y&&t.next.y!==t.y){let d=t.x+(s-t.y)*(t.next.x-t.x)/(t.next.y-t.y);if(d<=n&&d>r&&(r=d,a=t.x<t.next.x?t:t.next,d===n))return a}t=t.next}while(t!==e);if(!a)return null;let o=a,l=a.x,c=a.y,h=1/0;t=a;do{if(n>=t.x&&t.x>=l&&n!==t.x&&Fu(s<c?n:r,s,l,c,s<c?r:n,s,t.x,t.y)){let d=Math.abs(s-t.y)/(n-t.x);yr(t,i)&&(d<h||d===h&&(t.x>a.x||t.x===a.x&&Ed(a,t)))&&(a=t,h=d)}t=t.next}while(t!==o);return a}function Ed(i,e){return zt(i.prev,i,e.prev)<0&&zt(e.next,i,i.next)<0}function Td(i,e,t,n){let s=i;do s.z===0&&(s.z=hc(s.x,s.y,e,t,n)),s.prevZ=s.prev,s.nextZ=s.next,s=s.next;while(s!==i);s.prevZ.nextZ=null,s.prevZ=null,wd(s)}function wd(i){let e,t=1;do{let n=i,s;i=null;let r=null;for(e=0;n;){e++;let a=n,o=0;for(let c=0;c<t&&(o++,a=a.nextZ,!!a);c++);let l=t;for(;o>0||l>0&&a;)o!==0&&(l===0||!a||n.z<=a.z)?(s=n,n=n.nextZ,o--):(s=a,a=a.nextZ,l--),r?r.nextZ=s:i=s,s.prevZ=r,r=s;n=a}r.nextZ=null,t*=2}while(e>1);return i}function hc(i,e,t,n,s){return i=(i-t)*s|0,e=(e-n)*s|0,i=(i|i<<8)&16711935,i=(i|i<<4)&252645135,i=(i|i<<2)&858993459,i=(i|i<<1)&1431655765,e=(e|e<<8)&16711935,e=(e|e<<4)&252645135,e=(e|e<<2)&858993459,e=(e|e<<1)&1431655765,i|e<<1}function Ad(i){let e=i,t=i;do(e.x<t.x||e.x===t.x&&e.y<t.y)&&(t=e),e=e.next;while(e!==i);return t}function Fu(i,e,t,n,s,r,a,o){return(s-a)*(e-o)>=(i-a)*(r-o)&&(i-a)*(n-o)>=(t-a)*(e-o)&&(t-a)*(r-o)>=(s-a)*(n-o)}function Ys(i,e,t,n,s,r,a,o){return!(i===a&&e===o)&&Fu(i,e,t,n,s,r,a,o)}function Rd(i,e){return i.next.i!==e.i&&i.prev.i!==e.i&&!Cd(i,e)&&(yr(i,e)&&yr(e,i)&&Pd(i,e)&&(zt(i.prev,i,e.prev)||zt(i,e.prev,e))||ys(i,e)&&zt(i.prev,i,i.next)>0&&zt(e.prev,e,e.next)>0)}function zt(i,e,t){return(e.y-i.y)*(t.x-e.x)-(e.x-i.x)*(t.y-e.y)}function ys(i,e){return i.x===e.x&&i.y===e.y}function Bu(i,e,t,n){let s=Ca(zt(i,e,t)),r=Ca(zt(i,e,n)),a=Ca(zt(t,n,i)),o=Ca(zt(t,n,e));return!!(s!==r&&a!==o||s===0&&Ra(i,t,e)||r===0&&Ra(i,n,e)||a===0&&Ra(t,i,n)||o===0&&Ra(t,e,n))}function Ra(i,e,t){return e.x<=Math.max(i.x,t.x)&&e.x>=Math.min(i.x,t.x)&&e.y<=Math.max(i.y,t.y)&&e.y>=Math.min(i.y,t.y)}function Ca(i){return i>0?1:i<0?-1:0}function Cd(i,e){let t=i;do{if(t.i!==i.i&&t.next.i!==i.i&&t.i!==e.i&&t.next.i!==e.i&&Bu(t,t.next,i,e))return!0;t=t.next}while(t!==i);return!1}function yr(i,e){return zt(i.prev,i,i.next)<0?zt(i,e,i.next)>=0&&zt(i,i.prev,e)>=0:zt(i,e,i.prev)<0||zt(i,i.next,e)<0}function Pd(i,e){let t=i,n=!1,s=(i.x+e.x)/2,r=(i.y+e.y)/2;do t.y>r!=t.next.y>r&&t.next.y!==t.y&&s<(t.next.x-t.x)*(r-t.y)/(t.next.y-t.y)+t.x&&(n=!n),t=t.next;while(t!==i);return n}function Hu(i,e){let t=uc(i.i,i.x,i.y),n=uc(e.i,e.x,e.y),s=i.next,r=e.prev;return i.next=e,e.prev=i,t.next=s,s.prev=t,n.next=t,t.prev=n,r.next=n,n.prev=r,n}function Vh(i,e,t,n){let s=uc(i,e,t);return n?(s.next=n.next,s.prev=n,n.next.prev=s,n.next=s):(s.prev=s,s.next=s),s}function vr(i){i.next.prev=i.prev,i.prev.next=i.next,i.prevZ&&(i.prevZ.nextZ=i.nextZ),i.nextZ&&(i.nextZ.prevZ=i.prevZ)}function uc(i,e,t){return{i,x:e,y:t,prev:null,next:null,z:0,prevZ:null,nextZ:null,steiner:!1}}function Id(i,e,t,n){let s=0;for(let r=e,a=t-n;r<t;r+=n)s+=(i[a]-i[r])*(i[r+1]+i[a+1]),a=r;return s}var dc=class{static triangulate(e,t,n=2){return md(e,t,n)}},pi=class i{static area(e){let t=e.length,n=0;for(let s=t-1,r=0;r<t;s=r++)n+=e[s].x*e[r].y-e[r].x*e[s].y;return n*.5}static isClockWise(e){return i.area(e)<0}static triangulateShape(e,t){let n=[],s=[],r=[];Wh(e),Xh(n,e);let a=e.length;t.forEach(Wh);for(let l=0;l<t.length;l++)s.push(a),a+=t[l].length,Xh(n,t[l]);let o=dc.triangulate(n,s);for(let l=0;l<o.length;l+=3)r.push(o.slice(l,l+3));return r}};function Wh(i){let e=i.length;e>2&&i[e-1].equals(i[0])&&i.pop()}function Xh(i,e){for(let t=0;t<e.length;t++)i.push(e[t].x),i.push(e[t].y)}var Mr=class i extends eo{constructor(e=1,t=0){let n=(1+Math.sqrt(5))/2,s=[-1,n,0,1,n,0,-1,-n,0,1,-n,0,0,-1,n,0,1,n,0,-1,-n,0,1,-n,n,0,-1,n,0,1,-n,0,-1,-n,0,1],r=[0,11,5,0,5,1,0,1,7,0,7,10,0,10,11,1,5,9,5,11,4,11,10,2,10,7,6,7,1,8,3,9,4,3,4,2,3,2,6,3,6,8,3,8,9,4,9,5,2,4,11,6,2,10,8,6,7,9,8,1];super(s,r,e,t),this.type="IcosahedronGeometry",this.parameters={radius:e,detail:t}}static fromJSON(e){return new i(e.radius,e.detail)}};var Pt=class i extends bt{constructor(e=1,t=1,n=1,s=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:n,heightSegments:s};let r=e/2,a=t/2,o=Math.floor(n),l=Math.floor(s),c=o+1,h=l+1,d=e/o,u=t/l,f=[],m=[],_=[],p=[];for(let g=0;g<h;g++){let y=g*u-a;for(let S=0;S<c;S++){let v=S*d-r;m.push(v,-y,0),_.push(0,0,1),p.push(S/o),p.push(1-g/l)}}for(let g=0;g<l;g++)for(let y=0;y<o;y++){let S=y+c*g,v=y+c*(g+1),w=y+1+c*(g+1),T=y+1+c*g;f.push(S,v,T),f.push(v,w,T)}this.setIndex(f),this.setAttribute("position",new ut(m,3)),this.setAttribute("normal",new ut(_,3)),this.setAttribute("uv",new ut(p,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.widthSegments,e.heightSegments)}};var Sr=class i extends bt{constructor(e=new _s([new Ee(0,.5),new Ee(-.5,-.5),new Ee(.5,-.5)]),t=12){super(),this.type="ShapeGeometry",this.parameters={shapes:e,curveSegments:t};let n=[],s=[],r=[],a=[],o=0,l=0;if(Array.isArray(e)===!1)c(e);else for(let h=0;h<e.length;h++)c(e[h]),this.addGroup(o,l,h),o+=l,l=0;this.setIndex(n),this.setAttribute("position",new ut(s,3)),this.setAttribute("normal",new ut(r,3)),this.setAttribute("uv",new ut(a,2));function c(h){let d=s.length/3,u=h.extractPoints(t),f=u.shape,m=u.holes;pi.isClockWise(f)===!1&&(f=f.reverse());for(let p=0,g=m.length;p<g;p++){let y=m[p];pi.isClockWise(y)===!0&&(m[p]=y.reverse())}let _=pi.triangulateShape(f,m);for(let p=0,g=m.length;p<g;p++){let y=m[p];f=f.concat(y)}for(let p=0,g=f.length;p<g;p++){let y=f[p];s.push(y.x,y.y,0),r.push(0,0,1),a.push(y.x,y.y)}for(let p=0,g=_.length;p<g;p++){let y=_[p],S=y[0]+d,v=y[1]+d,w=y[2]+d;n.push(S,v,w),l+=3}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes;return Ld(t,e)}static fromJSON(e,t){let n=[];for(let s=0,r=e.shapes.length;s<r;s++){let a=t[e.shapes[s]];n.push(a)}return new i(n,e.curveSegments)}};function Ld(i,e){if(e.shapes=[],Array.isArray(i))for(let t=0,n=i.length;t<n;t++){let s=i[t];e.shapes.push(s.uuid)}else e.shapes.push(i.uuid);return e}var Nt=class i extends bt{constructor(e=1,t=32,n=16,s=0,r=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:e,widthSegments:t,heightSegments:n,phiStart:s,phiLength:r,thetaStart:a,thetaLength:o},t=Math.max(3,Math.floor(t)),n=Math.max(2,Math.floor(n));let l=Math.min(a+o,Math.PI),c=0,h=[],d=new O,u=new O,f=[],m=[],_=[],p=[];for(let g=0;g<=n;g++){let y=[],S=g/n,v=a+S*o,w=e*Math.cos(v),T=Math.sqrt(e*e-w*w),x=0;g===0&&a===0?x=.5/t:g===n&&l===Math.PI&&(x=-.5/t);for(let E=0;E<=t;E++){let I=E/t,R=s+I*r;d.x=-T*Math.cos(R),d.y=w,d.z=T*Math.sin(R),m.push(d.x,d.y,d.z),u.copy(d).normalize(),_.push(u.x,u.y,u.z),p.push(I+x,1-S),y.push(c++)}h.push(y)}for(let g=0;g<n;g++)for(let y=0;y<t;y++){let S=h[g][y+1],v=h[g][y],w=h[g+1][y],T=h[g+1][y+1];(g!==0||a>0)&&f.push(S,v,T),(g!==n-1||l<Math.PI)&&f.push(v,w,T)}this.setIndex(f),this.setAttribute("position",new ut(m,3)),this.setAttribute("normal",new ut(_,3)),this.setAttribute("uv",new ut(p,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.widthSegments,e.heightSegments,e.phiStart,e.phiLength,e.thetaStart,e.thetaLength)}};var Rn=class i extends bt{constructor(e=1,t=.4,n=12,s=48,r=Math.PI*2,a=0,o=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:e,tube:t,radialSegments:n,tubularSegments:s,arc:r,thetaStart:a,thetaLength:o},n=Math.floor(n),s=Math.floor(s);let l=[],c=[],h=[],d=[],u=new O,f=new O,m=new O;for(let _=0;_<=n;_++){let p=a+_/n*o;for(let g=0;g<=s;g++){let y=g/s*r;f.x=(e+t*Math.cos(p))*Math.cos(y),f.y=(e+t*Math.cos(p))*Math.sin(y),f.z=t*Math.sin(p),c.push(f.x,f.y,f.z),u.x=e*Math.cos(y),u.y=e*Math.sin(y),m.subVectors(f,u).normalize(),h.push(m.x,m.y,m.z),d.push(g/s),d.push(_/n)}}for(let _=1;_<=n;_++)for(let p=1;p<=s;p++){let g=(s+1)*_+p-1,y=(s+1)*(_-1)+p-1,S=(s+1)*(_-1)+p,v=(s+1)*_+p;l.push(g,y,v),l.push(y,S,v)}this.setIndex(l),this.setAttribute("position",new ut(c,3)),this.setAttribute("normal",new ut(h,3)),this.setAttribute("uv",new ut(d,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.tube,e.radialSegments,e.tubularSegments,e.arc,e.thetaStart,e.thetaLength)}};function Xi(i){let e={};for(let t in i){e[t]={};for(let n in i[t]){let s=i[t][n];if(Yh(s))s.isRenderTargetTexture?(Je("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][n]=null):e[t][n]=s.clone();else if(Array.isArray(s))if(Yh(s[0])){let r=[];for(let a=0,o=s.length;a<o;a++)r[a]=s[a].clone();e[t][n]=r}else e[t][n]=s.slice();else e[t][n]=s}}return e}function sn(i){let e={};for(let t=0;t<i.length;t++){let n=Xi(i[t]);for(let s in n)e[s]=n[s]}return e}function Yh(i){return i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)}function Nd(i){let e=[];for(let t=0;t<i.length;t++)e.push(i[t].clone());return e}function Hc(i){let e=i.getRenderTarget();return e===null?i.outputColorSpace:e.isXRRenderTarget===!0?e.texture.colorSpace:_t.workingColorSpace}var li={clone:Xi,merge:sn},Dd=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,Ud=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Bt=class extends Vn{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=Dd,this.fragmentShader=Ud,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=Xi(e.uniforms),this.uniformsGroups=Nd(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.linewidth=e.linewidth,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this.defaultAttributeValues=Object.assign({},e.defaultAttributeValues),this.index0AttributeName=e.index0AttributeName,this.uniformsNeedUpdate=e.uniformsNeedUpdate,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let s in this.uniforms){let a=this.uniforms[s].value;a&&a.isTexture?t.uniforms[s]={type:"t",value:a.toJSON(e).uuid}:a&&a.isColor?t.uniforms[s]={type:"c",value:a.getHex()}:a&&a.isVector2?t.uniforms[s]={type:"v2",value:a.toArray()}:a&&a.isVector3?t.uniforms[s]={type:"v3",value:a.toArray()}:a&&a.isVector4?t.uniforms[s]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?t.uniforms[s]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?t.uniforms[s]={type:"m4",value:a.toArray()}:t.uniforms[s]={value:a}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let n={};for(let s in this.extensions)this.extensions[s]===!0&&(n[s]=!0);return Object.keys(n).length>0&&(t.extensions=n),t}fromJSON(e,t){if(super.fromJSON(e,t),e.uniforms!==void 0)for(let n in e.uniforms){let s=e.uniforms[n];switch(this.uniforms[n]={},s.type){case"t":this.uniforms[n].value=t[s.value]||null;break;case"c":this.uniforms[n].value=new ie().setHex(s.value);break;case"v2":this.uniforms[n].value=new Ee().fromArray(s.value);break;case"v3":this.uniforms[n].value=new O().fromArray(s.value);break;case"v4":this.uniforms[n].value=new Dt().fromArray(s.value);break;case"m3":this.uniforms[n].value=new rt().fromArray(s.value);break;case"m4":this.uniforms[n].value=new At().fromArray(s.value);break;default:this.uniforms[n].value=s.value}}if(e.defines!==void 0&&(this.defines=e.defines),e.vertexShader!==void 0&&(this.vertexShader=e.vertexShader),e.fragmentShader!==void 0&&(this.fragmentShader=e.fragmentShader),e.glslVersion!==void 0&&(this.glslVersion=e.glslVersion),e.extensions!==void 0)for(let n in e.extensions)this.extensions[n]=e.extensions[n];return e.lights!==void 0&&(this.lights=e.lights),e.clipping!==void 0&&(this.clipping=e.clipping),this}},vs=class extends Bt{constructor(e){super(e),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},Le=class extends Vn{constructor(e){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new ie(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new ie(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=al,this.normalScale=new Ee(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new ni,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.defines={STANDARD:""},this.color.copy(e.color),this.roughness=e.roughness,this.metalness=e.metalness,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.roughnessMap=e.roughnessMap,this.metalnessMap=e.metalnessMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.envMapIntensity=e.envMapIntensity,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}},Fi=class extends Le{constructor(e){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new Ee(1,1),this.clearcoatNormalMap=null,this.diffuseRoughnessMap=null,this.ior=1.5,this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessMinimum=100,this.iridescenceThicknessMaximum=400,this.iridescenceThicknessMap=null,this.sheenColor=new ie(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new ie(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new ie(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._diffuseRoughness=0,this._dispersion=0,this._iridescence=0,this._retroreflectivity=0,this._sheen=0,this._transmission=0,this.setValues(e)}get anisotropy(){return this._anisotropy}set anisotropy(e){this._anisotropy>0!=e>0&&this.version++,this._anisotropy=e}get clearcoat(){return this._clearcoat}set clearcoat(e){this._clearcoat>0!=e>0&&this.version++,this._clearcoat=e}get diffuseRoughness(){return this._diffuseRoughness}set diffuseRoughness(e){this._diffuseRoughness>0!=e>0&&this.version++,this._diffuseRoughness=e}get iridescence(){return this._iridescence}set iridescence(e){this._iridescence>0!=e>0&&this.version++,this._iridescence=e}get dispersion(){return this._dispersion}set dispersion(e){this._dispersion>0!=e>0&&this.version++,this._dispersion=e}get reflectivity(){return mt(2.5*(this.ior-1)/(this.ior+1),0,1)}set reflectivity(e){this.ior=(1+.4*e)/(1-.4*e)}get retroreflectivity(){return this._retroreflectivity}set retroreflectivity(e){this._retroreflectivity>0!=e>0&&this.version++,this._retroreflectivity=e}get sheen(){return this._sheen}set sheen(e){this._sheen>0!=e>0&&this.version++,this._sheen=e}get transmission(){return this._transmission}set transmission(e){this._transmission>0!=e>0&&this.version++,this._transmission=e}get iridescenceThicknessRange(){return yn('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),[this.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum]}set iridescenceThicknessRange(e){yn('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),this.iridescenceThicknessMinimum=e[0],this.iridescenceThicknessMaximum=e[1]}copy(e){return super.copy(e),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=e.anisotropy,this.anisotropyRotation=e.anisotropyRotation,this.anisotropyMap=e.anisotropyMap,this.clearcoat=e.clearcoat,this.clearcoatMap=e.clearcoatMap,this.clearcoatRoughness=e.clearcoatRoughness,this.clearcoatRoughnessMap=e.clearcoatRoughnessMap,this.clearcoatNormalMap=e.clearcoatNormalMap,this.clearcoatNormalScale.copy(e.clearcoatNormalScale),this.diffuseRoughness=e.diffuseRoughness,this.diffuseRoughnessMap=e.diffuseRoughnessMap,this.dispersion=e.dispersion,this.ior=e.ior,this.iridescence=e.iridescence,this.iridescenceMap=e.iridescenceMap,this.iridescenceIOR=e.iridescenceIOR,this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum,this.iridescenceThicknessMap=e.iridescenceThicknessMap,this.retroreflectivity=e.retroreflectivity,this.sheen=e.sheen,this.sheenColor.copy(e.sheenColor),this.sheenColorMap=e.sheenColorMap,this.sheenRoughness=e.sheenRoughness,this.sheenRoughnessMap=e.sheenRoughnessMap,this.transmission=e.transmission,this.transmissionMap=e.transmissionMap,this.thickness=e.thickness,this.thicknessMap=e.thicknessMap,this.attenuationDistance=e.attenuationDistance,this.attenuationColor.copy(e.attenuationColor),this.specularIntensity=e.specularIntensity,this.specularIntensityMap=e.specularIntensityMap,this.specularColor.copy(e.specularColor),this.specularColorMap=e.specularColorMap,this}};var oo=class extends Vn{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=Su,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},lo=class extends Vn{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}};function as(i,e){return!i||i.constructor===e?i:typeof e.BYTES_PER_ELEMENT=="number"?new e(i):Array.prototype.slice.call(i)}function Pa(i){return i!==void 0&&i.inTangents!==void 0&&i.outTangents!==void 0}var gi=class{constructor(e,t,n,s){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=s!==void 0?s:new t.constructor(n),this.sampleValues=t,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,n=this._cachedIndex,s=t[n],r=t[n-1];n:{e:{let a;t:{i:if(!(e<s)){for(let o=n+2;;){if(s===void 0){if(e<r)break i;return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(r=s,s=t[++n],e<s)break e}a=t.length;break t}if(!(e>=r)){let o=t[1];e<o&&(n=2,r=o);for(let l=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===l)break;if(s=r,r=t[--n-1],e>=r)break e}a=n,n=0;break t}break n}for(;n<a;){let o=n+a>>>1;e<t[o]?a=o:n=o+1}if(s=t[n],r=t[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(s===void 0)return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,s)}return this.interpolate_(n,r,e,s)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,s=this.valueSize,r=e*s;for(let a=0;a!==s;++a)t[a]=n[r+a];return t}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},co=class extends gi{constructor(e,t,n,s){super(e,t,n,s),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:ac,endingEnd:ac}}intervalChanged_(e,t,n){let s=this.parameterPositions,r=e-2,a=e+1,o=s[r],l=s[a];if(o===void 0)switch(this.getSettings_().endingStart){case oc:r=e,o=2*t-n;break;case lc:r=s.length-2,o=t+s[r]-s[r+1];break;default:r=e,o=n}if(l===void 0)switch(this.getSettings_().endingEnd){case oc:a=e,l=2*n-t;break;case lc:a=1,l=n+s[1]-s[0];break;default:a=e-1,l=t}let c=(n-t)*.5,h=this.valueSize;this._weightPrev=c/(t-o),this._weightNext=c/(l-n),this._offsetPrev=r*h,this._offsetNext=a*h}interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,h=this._offsetPrev,d=this._offsetNext,u=this._weightPrev,f=this._weightNext,m=(n-t)/(s-t),_=m*m,p=_*m,g=-u*p+2*u*_-u*m,y=(1+u)*p+(-1.5-2*u)*_+(-.5+u)*m+1,S=(-1-f)*p+(1.5+f)*_+.5*m,v=f*p-f*_;for(let w=0;w!==o;++w)r[w]=g*a[h+w]+y*a[c+w]+S*a[l+w]+v*a[d+w];return r}},ho=class extends gi{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,h=(n-t)/(s-t),d=1-h;for(let u=0;u!==o;++u)r[u]=a[c+u]*d+a[l+u]*h;return r}},uo=class extends gi{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e){return this.copySampleValue_(e-1)}},fo=class extends gi{interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,h=this.inTangents,d=this.outTangents;if(!h||!d){let m=(n-t)/(s-t),_=1-m;for(let p=0;p!==o;++p)r[p]=a[c+p]*_+a[l+p]*m;return r}let u=o*2,f=e-1;for(let m=0;m!==o;++m){let _=a[c+m],p=a[l+m],g=f*u+m*2,y=d[g],S=d[g+1],v=e*u+m*2,w=h[v],T=h[v+1],x=Fd(n,t,y,w,s);r[m]=zu(x,_,S,T,p)}return r}};function zu(i,e,t,n,s){let r=1-i;return r*r*r*e+3*r*r*i*t+3*r*i*i*n+i*i*i*s}function Od(i,e,t,n,s){let r=1-i;return 3*r*r*(t-e)+6*r*i*(n-t)+3*i*i*(s-n)}function Fd(i,e,t,n,s){let r=(i-e)/(s-e);for(let a=0;a<8;a++){let o=zu(r,e,t,n,s)-i;if(Math.abs(o)<1e-10)break;let l=Od(r,e,t,n,s);if(Math.abs(l)<1e-10)break;r=Math.max(0,Math.min(1,r-o/l))}return r}var pn=class{constructor(e,t,n,s){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=as(t,this.TimeBufferType),this.values=as(n,this.ValueBufferType),this.setInterpolation(s||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,n;if(t.toJSON!==this.toJSON)n=t.toJSON(e);else{n={name:e.name,times:as(e.times,Array),values:as(e.values,Array)};let s=e.getInterpolation();s!==e.DefaultInterpolation&&(n.interpolation=s),Pa(e.settings)&&(n.settings={inTangents:as(e.settings.inTangents,Array),outTangents:as(e.settings.outTangents,Array)})}return n.type=e.ValueTypeName,n}InterpolantFactoryMethodDiscrete(e){return new uo(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new ho(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new co(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodBezier(e){let t=new fo(this.times,this.values,this.getValueSize(),e);return this.settings&&(t.inTangents=this.settings.inTangents,t.outTangents=this.settings.outTangents),t}setInterpolation(e){let t;switch(e){case Zs:t=this.InterpolantFactoryMethodDiscrete;break;case Wa:t=this.InterpolantFactoryMethodLinear;break;case Da:t=this.InterpolantFactoryMethodSmooth;break;case rc:t=this.InterpolantFactoryMethodBezier;break}if(t===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return Je("KeyframeTrack:",n),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Zs;case this.InterpolantFactoryMethodLinear:return Wa;case this.InterpolantFactoryMethodSmooth:return Da;case this.InterpolantFactoryMethodBezier:return rc}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let n=0,s=t.length;n!==s;++n)t[n]+=e;Pa(this.settings)&&(qh(this.settings.inTangents,e),qh(this.settings.outTangents,e))}return this}scale(e){if(e!==1){let t=this.times;for(let n=0,s=t.length;n!==s;++n)t[n]*=e;Pa(this.settings)&&($h(this.settings.inTangents,e),$h(this.settings.outTangents,e))}return this}trim(e,t){let n=this.times,s=n.length,r=0,a=s-1;for(;r!==s&&n[r]<e;)++r;for(;a!==-1&&n[a]>t;)--a;if(++a,r!==0||a!==s){r>=a&&(a=Math.max(a,1),r=a-1);let o=this.getValueSize();this.times=n.slice(r,a),this.values=this.values.slice(r*o,a*o)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(et("KeyframeTrack: Invalid value size in track.",this),e=!1);let n=this.times,s=this.values,r=n.length;r===0&&(et("KeyframeTrack: Track is empty.",this),e=!1);let a=null;for(let o=0;o!==r;o++){let l=n[o];if(typeof l=="number"&&isNaN(l)){et("KeyframeTrack: Time is not a valid number.",this,o,l),e=!1;break}if(a!==null&&a>l){et("KeyframeTrack: Out of order keys.",this,o,l,a),e=!1;break}a=l}if(s!==void 0&&B0(s))for(let o=0,l=s.length;o!==l;++o){let c=s[o];if(isNaN(c)){et("KeyframeTrack: Value is not a valid number.",this,o,c),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),n=this.getValueSize(),s=this.getInterpolation()===Da,r=e.length-1,a=1;for(let o=1;o<r;++o){let l=!1,c=e[o],h=e[o+1];if(c!==h&&(o!==1||c!==e[0]))if(s)l=!0;else{let d=o*n,u=d-n,f=d+n;for(let m=0;m!==n;++m){let _=t[d+m];if(_!==t[u+m]||_!==t[f+m]){l=!0;break}}}if(l){if(o!==a){e[a]=e[o];let d=o*n,u=a*n;for(let f=0;f!==n;++f)t[u+f]=t[d+f]}++a}}if(r>0){e[a]=e[r];for(let o=r*n,l=a*n,c=0;c!==n;++c)t[l+c]=t[o+c];++a}return a!==e.length?(this.times=e.slice(0,a),this.values=t.slice(0,a*n)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),n=this.constructor,s=new n(this.name,e,t);return s.createInterpolant=this.createInterpolant,Pa(this.settings)&&(s.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),s}};function qh(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]+=e}function $h(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]*=e}pn.prototype.ValueTypeName="";pn.prototype.TimeBufferType=Float32Array;pn.prototype.ValueBufferType=Float32Array;pn.prototype.DefaultInterpolation=Wa;var xi=class extends pn{constructor(e,t,n){super(e,t,n)}};xi.prototype.ValueTypeName="bool";xi.prototype.ValueBufferType=Array;xi.prototype.DefaultInterpolation=Zs;xi.prototype.InterpolantFactoryMethodLinear=void 0;xi.prototype.InterpolantFactoryMethodSmooth=void 0;var po=class extends pn{constructor(e,t,n,s){super(e,t,n,s)}};po.prototype.ValueTypeName="color";var mo=class extends pn{constructor(e,t,n,s){super(e,t,n,s)}};mo.prototype.ValueTypeName="number";var go=class extends gi{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=(n-t)/(s-t),c=e*o;for(let h=c+o;c!==h;c+=4)vn.slerpFlat(r,0,a,c-o,a,c,l);return r}},br=class extends pn{constructor(e,t,n,s){super(e,t,n,s)}InterpolantFactoryMethodLinear(e){return new go(this.times,this.values,this.getValueSize(),e)}};br.prototype.ValueTypeName="quaternion";br.prototype.InterpolantFactoryMethodSmooth=void 0;var _i=class extends pn{constructor(e,t,n){super(e,t,n)}};_i.prototype.ValueTypeName="string";_i.prototype.ValueBufferType=Array;_i.prototype.DefaultInterpolation=Zs;_i.prototype.InterpolantFactoryMethodLinear=void 0;_i.prototype.InterpolantFactoryMethodSmooth=void 0;var xo=class extends pn{constructor(e,t,n,s){super(e,t,n,s)}};xo.prototype.ValueTypeName="vector";var _o=class{constructor(e,t,n){let s=this,r=!1,a=0,o=0,l,c=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=n,this._abortController=null,this.itemStart=function(h){o++,r===!1&&s.onStart!==void 0&&s.onStart(h,a,o),r=!0},this.itemEnd=function(h){a++,s.onProgress!==void 0&&s.onProgress(h,a,o),a===o&&(r=!1,s.onLoad!==void 0&&s.onLoad())},this.itemError=function(h){s.onError!==void 0&&s.onError(h)},this.resolveURL=function(h){return h=h.normalize("NFC"),l?l(h):h},this.setURLModifier=function(h){return l=h,this},this.addHandler=function(h,d){return c.push(h,d),this},this.removeHandler=function(h){let d=c.indexOf(h);return d!==-1&&c.splice(d,2),this},this.getHandler=function(h){for(let d=0,u=c.length;d<u;d+=2){let f=c[d],m=c[d+1];if(f.global&&(f.lastIndex=0),f.test(h))return m}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},ku=new _o,yo=class{constructor(e){this.manager=e!==void 0?e:ku,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(e,t){let n=this;return new Promise(function(s,r){n.load(e,s,t,r)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}setPriority(e){return this.priority=e,this}setCache(e){return this.cache=e,this}abort(){return this}};yo.DEFAULT_MATERIAL_NAME="__DEFAULT";var Bi=class extends Ct{static registerNode(e){this.prototype._lightNode=e}constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new ie(e),this.intensity=t}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,t}},Er=class extends Bi{constructor(e,t,n){super(e,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(Ct.DEFAULT_UP),this.updateMatrix(),this.groundColor=new ie(t)}copy(e,t){return super.copy(e,t),this.groundColor.copy(e.groundColor),this}toJSON(e){let t=super.toJSON(e);return t.object.groundColor=this.groundColor.getHex(),t}},sc=new At,Zh=new O,Kh=new O,Tr=class{constructor(e){this.camera=e,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new Ee(512,512),this.mapType=cn,this.map=null,this.mapPass=null,this.matrix=new At,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new mi,this._frameExtents=new Ee(1,1),this._viewportCount=1,this._viewports=[new Dt(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera;Zh.setFromMatrixPosition(e.matrixWorld),t.position.copy(Zh),Kh.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(Kh),t.updateMatrixWorld(),this._updateMatrix(t,this.matrix,this._frustum)}_updateMatrix(e,t,n,s){sc.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),n.setFromProjectionMatrix(sc,e.coordinateSystem,e.reversedDepth);let r=this._frameExtents,a=s?s.z/r.x:1,o=s?s.w/r.y:1,l=s?s.x/r.x:0,c=s?s.y/r.y:0;e.coordinateSystem===us||e.reversedDepth?t.set(.5*a,0,0,.5*a+l,0,.5*o,0,.5*o+c,0,0,1,0,0,0,0,1):t.set(.5*a,0,0,.5*a+l,0,.5*o,0,.5*o+c,0,0,.5,.5,0,0,0,1),t.multiply(sc)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.intensity=e.intensity,this.bias=e.bias,this.radius=e.radius,this.autoUpdate=e.autoUpdate,this.needsUpdate=e.needsUpdate,this.normalBias=e.normalBias,this.blurSamples=e.blurSamples,this.mapSize.copy(e.mapSize),this.mapType=e.mapType,this.biasNode=e.biasNode,this.filterNode=e.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return e.intensity=this.intensity,e.bias=this.bias,e.normalBias=this.normalBias,e.radius=this.radius,e.autoUpdate=this.autoUpdate,e.blurSamples=this.blurSamples,e.mapSize=this.mapSize.toArray(),e.mapType=this.mapType,e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}},Ia=new O,La=new vn,Bn=new O,wr=class extends Ct{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new At,this.projectionMatrix=new At,this.projectionMatrixInverse=new At,this.coordinateSystem=_n,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorld.decompose(Ia,La,Bn),Bn.x===1&&Bn.y===1&&Bn.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Ia,La,Bn.set(1,1,1)).invert()}updateWorldMatrix(e,t,n=!1){let s=super.updateWorldMatrix(e,t,n);return this.matrixWorld.decompose(Ia,La,Bn),Bn.x===1&&Bn.y===1&&Bn.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Ia,La,Bn.set(1,1,1)).invert(),s}clone(){return new this.constructor().copy(this)}},fi=new O,Jh=new Ee,Qh=new Ee,nn=class extends wr{constructor(e=50,t=1,n=.1,s=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=n,this.far=s,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=Xa*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan(Il*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return Xa*2*Math.atan(Math.tan(Il*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(e,t,n){fi.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),t.set(fi.x,fi.y).multiplyScalar(-e/fi.z),fi.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(fi.x,fi.y).multiplyScalar(-e/fi.z)}getViewSize(e,t){return this.getViewBounds(e,Jh,Qh),t.subVectors(Qh,Jh)}setViewOffset(e,t,n,s,r,a){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan(Il*.5*this.fov)/this.zoom,n=2*t,s=this.aspect*n,r=-.5*s,a=this.view;if(this.view!==null&&this.view.enabled){let l=a.fullWidth,c=a.fullHeight;r+=a.offsetX*s/l,t-=a.offsetY*n/c,s*=a.width/l,n*=a.height/c}let o=this.filmOffset;o!==0&&(r+=e*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+s,t,t-n,e,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}};var fc=class extends Tr{constructor(){super(new nn(90,1,.5,500)),this.isPointLightShadow=!0}},Hi=class extends Bi{constructor(e,t,n=0,s=2){super(e,t),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=s,this.shadow=new fc}get power(){return this.intensity*4*Math.PI}set power(e){this.intensity=e/(4*Math.PI)}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.decay=e.decay,this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.distance=this.distance,t.object.decay=this.decay,t.object.shadow=this.shadow.toJSON(),t}},zi=class extends wr{constructor(e=-1,t=1,n=1,s=-1,r=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=n,this.bottom=s,this.near=r,this.far=a,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,n,s,r,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,s=(this.top+this.bottom)/2,r=n-e,a=n+e,o=s+t,l=s-t;if(this.view!==null&&this.view.enabled){let c=(this.right-this.left)/this.view.fullWidth/this.zoom,h=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=c*this.view.offsetX,a=r+c*this.view.width,o-=h*this.view.offsetY,l=o-h*this.view.height}this.projectionMatrix.makeOrthographic(r,a,o,l,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},pc=class extends Tr{constructor(){super(new zi(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},Ar=class extends Bi{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(Ct.DEFAULT_UP),this.updateMatrix(),this.target=new Ct,this.shadow=new pc}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t.object.target=this.target.uuid,t}},Rr=class extends Bi{constructor(e,t){super(e,t),this.isAmbientLight=!0,this.type="AmbientLight"}};var os=-90,ls=1,Ms=class extends Ct{constructor(e,t,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let s=new nn(os,ls,e,t);s.layers=this.layers,this.add(s);let r=new nn(os,ls,e,t);r.layers=this.layers,this.add(r);let a=new nn(os,ls,e,t);a.layers=this.layers,this.add(a);let o=new nn(os,ls,e,t);o.layers=this.layers,this.add(o);let l=new nn(os,ls,e,t);l.layers=this.layers,this.add(l);let c=new nn(os,ls,e,t);c.layers=this.layers,this.add(c)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[n,s,r,a,o,l]=t;for(let c of t)this.remove(c);if(e===_n)n.up.set(0,1,0),n.lookAt(1,0,0),s.up.set(0,1,0),s.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),l.up.set(0,1,0),l.lookAt(0,0,-1);else if(e===us)n.up.set(0,-1,0),n.lookAt(-1,0,0),s.up.set(0,-1,0),s.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),l.up.set(0,-1,0),l.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let c of t)this.add(c),c.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:s}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[r,a,o,l,c,h]=this.children,d=e.getRenderTarget(),u=e.getActiveCubeFace(),f=e.getActiveMipmapLevel(),m=e.xr.enabled;e.xr.enabled=!1;let _=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let p=!1;e.isWebGLRenderer===!0?p=e.state.buffers.depth.getReversed():p=e.reversedDepthBuffer,e.setRenderTarget(n,0,s),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,r),e.setRenderTarget(n,1,s),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,a),e.setRenderTarget(n,2,s),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,o),e.setRenderTarget(n,3,s),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,l),e.setRenderTarget(n,4,s),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,c),n.texture.mipmapsAutoUpdate=_,e.setRenderTarget(n,5,s),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,h),e.setRenderTarget(d,u,f),e.xr.enabled=m,n.texture.needsPMREMUpdate=!0}},vo=class extends nn{constructor(e=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=e,this.perCameraFrustumCulled=!1}},Cr=class{constructor(){this._previousTime=0,this._currentTime=0,this._startTime=performance.now(),this._delta=0,this._elapsed=0,this._timescale=1,this._document=null,this._pageVisibilityHandler=null}connect(e){this._document=e,e.hidden!==void 0&&(this._pageVisibilityHandler=Bd.bind(this),e.addEventListener("visibilitychange",this._pageVisibilityHandler,!1))}disconnect(){this._pageVisibilityHandler!==null&&(this._document.removeEventListener("visibilitychange",this._pageVisibilityHandler),this._pageVisibilityHandler=null),this._document=null}getDelta(){return this._delta/1e3}getElapsed(){return this._elapsed/1e3}getTimescale(){return this._timescale}setTimescale(e){return this._timescale=e,this}reset(){return this._currentTime=performance.now()-this._startTime,this}dispose(){this.disconnect()}update(e){return this._pageVisibilityHandler!==null&&this._document.hidden===!0?this._delta=0:(this._previousTime=this._currentTime,this._currentTime=(e!==void 0?e:performance.now())-this._startTime,this._delta=(this._currentTime-this._previousTime)*this._timescale,this._elapsed+=this._delta),this}};function Bd(){this._document.hidden===!1&&this.reset()}var zc="\\[\\]\\.:\\/",Hd=new RegExp("["+zc+"]","g"),kc="[^"+zc+"]",zd="[^"+zc.replace("\\.","")+"]",kd=/((?:WC+[\/:])*)/.source.replace("WC",kc),Gd=/(WCOD+)?/.source.replace("WCOD",zd),Vd=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",kc),Wd=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",kc),Xd=new RegExp("^"+kd+Gd+Vd+Wd+"$"),Yd=["material","materials","bones","map"],Na=["__proto__","constructor","prototype"],mc=class{constructor(e,t,n){let s=n||Ft.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,s)}getValue(e,t){this.bind();let n=this._targetGroup.nCachedObjects_,s=this._bindings[n];s!==void 0&&s.getValue(e,t)}setValue(e,t){let n=this._bindings;for(let s=this._targetGroup.nCachedObjects_,r=n.length;s!==r;++s)n[s].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].unbind()}},Ft=class i{constructor(e,t,n){this.path=t,this.parsedPath=n||i.parseTrackName(t),this.node=i.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,n){return e&&e.isAnimationObjectGroup?new i.Composite(e,t,n):new i(e,t,n)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(Hd,"")}static parseTrackName(e){let t=Xd.exec(e);if(t===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+e);let n={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},s=n.nodeName&&n.nodeName.lastIndexOf(".");if(s!==void 0&&s!==-1){let r=n.nodeName.substring(s+1);Yd.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,s),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+e);return n}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let n=e.skeleton.getBoneByName(t);if(n!==void 0)return n}if(e.children){let n=function(r){for(let a=0;a<r.length;a++){let o=r[a];if(o.name===t||o.uuid===t)return o;let l=n(o.children);if(l)return l}return null},s=n(e.children);if(s)return s}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)e[t++]=n[s]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,n=t.objectName,s=t.propertyName,r=t.propertyIndex;if(e||(e=i.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){Je("PropertyBinding: No target node found for track: "+this.path+".");return}if(Na.includes(n)||Na.includes(t.objectIndex)||Na.includes(s)||Na.includes(r)){et("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(n){let c=t.objectIndex;switch(n){case"materials":if(!e.material){et("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){et("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){et("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let h=0;h<e.length;h++)if(e[h].name===c){c=h;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){et("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){et("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[n]===void 0){et("PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[n]}if(c!==void 0){if(e[c]===void 0){et("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[c]}}let a=e[s];if(a===void 0){let c=t.nodeName;et("PropertyBinding: Trying to update property for track: "+c+"."+s+" but it wasn't found.",e);return}let o=this.Versioning.None;this.targetObject=e,e.isMaterial===!0?o=this.Versioning.NeedsUpdate:e.isObject3D===!0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let l=this.BindingType.Direct;if(r!==void 0){if(s==="morphTargetInfluences"){if(!e.geometry){et("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){et("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[r]!==void 0&&(r=e.morphTargetDictionary[r])}if(a[r]===void 0){et("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",e);return}l=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=r}else a.fromArray!==void 0&&a.toArray!==void 0?(l=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(l=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=s;this.getValue=this.GetterByBindingType[l],this.setValue=this.SetterByBindingTypeAndVersioning[l][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Ft.Composite=mc;Ft.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Ft.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Ft.prototype.GetterByBindingType=[Ft.prototype._getValue_direct,Ft.prototype._getValue_array,Ft.prototype._getValue_arrayElement,Ft.prototype._getValue_toArray];Ft.prototype.SetterByBindingTypeAndVersioning=[[Ft.prototype._setValue_direct,Ft.prototype._setValue_direct_setNeedsUpdate,Ft.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Ft.prototype._setValue_array,Ft.prototype._setValue_array_setNeedsUpdate,Ft.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Ft.prototype._setValue_arrayElement,Ft.prototype._setValue_arrayElement_setNeedsUpdate,Ft.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Ft.prototype._setValue_fromArray,Ft.prototype._setValue_fromArray_setNeedsUpdate,Ft.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var e3=new Float32Array(1);var gc=class{static{this.prototype.isMatrix2=!0}constructor(e,t,n,s){this.elements=[1,0,0,1],e!==void 0&&this.set(e,t,n,s)}identity(){return this.set(1,0,0,1),this}fromArray(e,t=0){for(let n=0;n<4;n++)this.elements[n]=e[n+t];return this}set(e,t,n,s){let r=this.elements;return r[0]=e,r[2]=t,r[1]=n,r[3]=s,this}};function Gc(i,e,t,n){let s=qd(n);switch(t){case Cc:return i*e;case wo:return i*e/s.components*s.byteLength;case Ao:return i*e/s.components*s.byteLength;case Si:return i*e*2/s.components*s.byteLength;case Ro:return i*e*2/s.components*s.byteLength;case Pc:return i*e*3/s.components*s.byteLength;case Pn:return i*e*4/s.components*s.byteLength;case Co:return i*e*4/s.components*s.byteLength;case Br:case Hr:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case zr:case kr:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Io:case No:return Math.max(i,16)*Math.max(e,8)/4;case Po:case Lo:return Math.max(i,8)*Math.max(e,8)/2;case Do:case Uo:case Fo:case Bo:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case Oo:case Gr:case Ho:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case zo:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case ko:return Math.floor((i+4)/5)*Math.floor((e+3)/4)*16;case Go:return Math.floor((i+4)/5)*Math.floor((e+4)/5)*16;case Vo:return Math.floor((i+5)/6)*Math.floor((e+4)/5)*16;case Wo:return Math.floor((i+5)/6)*Math.floor((e+5)/6)*16;case Xo:return Math.floor((i+7)/8)*Math.floor((e+4)/5)*16;case Yo:return Math.floor((i+7)/8)*Math.floor((e+5)/6)*16;case qo:return Math.floor((i+7)/8)*Math.floor((e+7)/8)*16;case $o:return Math.floor((i+9)/10)*Math.floor((e+4)/5)*16;case Zo:return Math.floor((i+9)/10)*Math.floor((e+5)/6)*16;case Ko:return Math.floor((i+9)/10)*Math.floor((e+7)/8)*16;case Jo:return Math.floor((i+9)/10)*Math.floor((e+9)/10)*16;case Qo:return Math.floor((i+11)/12)*Math.floor((e+9)/10)*16;case jo:return Math.floor((i+11)/12)*Math.floor((e+11)/12)*16;case el:case tl:case nl:return Math.ceil(i/4)*Math.ceil(e/4)*16;case il:case sl:return Math.ceil(i/4)*Math.ceil(e/4)*8;case Vr:case rl:return Math.ceil(i/4)*Math.ceil(e/4)*16}throw new Error(`Unable to determine texture byte length for ${t} format.`)}function qd(i){switch(i){case cn:case Tc:return{byteLength:1,components:1};case bs:case wc:case qt:return{byteLength:2,components:1};case Eo:case To:return{byteLength:2,components:4};case Cn:case bo:case mn:return{byteLength:4,components:1};case Ac:case Rc:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${i}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?Je("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");function c0(){let i=null,e=!1,t=null,n=null;function s(r,a){n=i.requestAnimationFrame(s),t(r,a)}return{start:function(){e!==!0&&t!==null&&i!==null&&(n=i.requestAnimationFrame(s),e=!0)},stop:function(){i!==null&&i.cancelAnimationFrame(n),e=!1},setAnimationLoop:function(r){t=r},setContext:function(r){i=r}}}function Zd(i){let e=new WeakMap;function t(l,c){let h=l.array,d=l.usage,u=h.byteLength,f=i.createBuffer();i.bindBuffer(c,f),i.bufferData(c,h,d),l.onUploadCallback();let m;if(h instanceof Float32Array)m=i.FLOAT;else if(typeof Float16Array<"u"&&h instanceof Float16Array)m=i.HALF_FLOAT;else if(h instanceof Uint16Array)m=i.UNSIGNED_SHORT;else if(h instanceof Int16Array)m=i.SHORT;else if(h instanceof Uint32Array)m=i.UNSIGNED_INT;else if(h instanceof Int32Array)m=i.INT;else if(h instanceof Int8Array)m=i.BYTE;else if(h instanceof Uint8Array)m=i.UNSIGNED_BYTE;else if(h instanceof Uint8ClampedArray)m=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+h);return{buffer:f,type:m,bytesPerElement:h.BYTES_PER_ELEMENT,version:l.version,size:u}}function n(l,c,h){let d=c.array,u=c.updateRanges;if(i.bindBuffer(h,l),u.length===0)i.bufferSubData(h,0,d);else{u.sort(s);let f=0;for(let m=1;m<u.length;m++){let _=u[f],p=u[m];p.start<=_.start+_.count+1?_.count=Math.max(_.count,p.start+p.count-_.start):(++f,u[f]=p)}u.length=f+1;for(let m=0,_=u.length;m<_;m++){let p=u[m];i.bufferSubData(h,p.start*d.BYTES_PER_ELEMENT,d,p.start,p.count)}c.clearUpdateRanges()}c.onUploadCallback()}function s(l,c){return l.start-c.start}function r(l){return l.isInterleavedBufferAttribute&&(l=l.data),e.get(l)}function a(l){l.isInterleavedBufferAttribute&&(l=l.data);let c=e.get(l);c&&(i.deleteBuffer(c.buffer),e.delete(l))}function o(l,c){if(l.isInterleavedBufferAttribute&&(l=l.data),l.isGLBufferAttribute){let d=e.get(l);(!d||d.version<l.version)&&e.set(l,{buffer:l.buffer,type:l.type,bytesPerElement:l.elementSize,version:l.version});return}let h=e.get(l);if(h===void 0)e.set(l,t(l,c));else if(h.version<l.version){if(h.size!==l.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(h.buffer,l,c),h.version=l.version}}return{get:r,remove:a,update:o}}var Kd=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Jd=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,Qd=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,jd=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,ef=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,tf=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,nf=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	#if defined( STANDARD )
		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );
	#else
		reflectedLight.indirectDiffuse *= ambientOcclusion;
	#endif
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );
	#endif
#endif`,sf=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,rf=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,af=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,of=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,lf=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,cf=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,hf=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,uf=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,df=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,ff=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,pf=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,mf=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,gf=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,xf=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,_f=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,yf=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,vf=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,Mf=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,Sf=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,bf=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,Ef=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,Tf=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,wf="gl_FragColor = linearToOutputTexel( gl_FragColor );",Af=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,Rf=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,Cf=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,Pf=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,If=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,Lf=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,Nf=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,Df=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,Uf=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,Of=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,Ff=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( textureLod( gradientMap, coord, 0.0 ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,Bf=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,Hf=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,zf=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,kf=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {
		float alpha = pow2( roughness );
		float t = 2.0 * alpha / ( 1.0 + alpha );
		float dotRL = dot( radianceVec, hemiLight.direction );
		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );
		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );
		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );
		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );
		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );
		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;
	}
#endif
vec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {
	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;
	#if ( NUM_HEMI_LIGHTS > 0 )
		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );
		}
		#pragma unroll_loop_end
	#endif
	return radiance;
}
#include <lightprobes_pars_fragment>`,Gf=`#ifdef USE_ANISOTROPY
	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
		vec3 bentNormal = cross( bitangent, viewDir );
		bentNormal = normalize( cross( bentNormal, bitangent ) );
		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
	}
#endif
#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,Vf=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,Wf=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,Xf=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Yf=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,qf=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,$f=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = textureLod( ltc_1, uv, 0.0 );
		vec4 t2 = textureLod( ltc_2, uv, 0.0 );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );
			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}
vec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {
	vec3 a = 2.0404 * albedo - 0.3324;
	vec3 b = - 4.7951 * albedo + 0.6417;
	vec3 c = 2.7552 * albedo + 0.6903;
	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );
}`,Zf=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 radianceNormal = geometryNormal;
	#endif
	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );
	#ifdef USE_RETROREFLECTION
		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );
	#endif
	vec3 clearcoatRadiance = vec3( 0.0 );
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Kf=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			irradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Jf=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,Qf=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
uniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );
	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,jf=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,e1=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,t1=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,n1=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,i1=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,s1=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,r1=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,a1=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,o1=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,l1=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,c1=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,h1=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,u1=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,d1=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,f1=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,p1=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,m1=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,g1=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,x1=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,_1=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,y1=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,v1=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,M1=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,S1=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,b1=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,E1=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,T1=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,w1=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,A1=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,R1=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,C1=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,P1=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,I1=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,L1=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,N1=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,D1=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,U1=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,O1=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,F1=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,B1=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,H1=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,z1=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,k1=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,G1=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,V1=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,W1=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,X1=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,Y1=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,q1=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,$1=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,Z1=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,K1=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,J1=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Q1=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,j1=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
#ifndef ENVMAP_TYPE_PMREM
vec3 cubeDirection( int axis, float side, vec2 uv ) {
	vec3 d = vec3( 2.0 * uv - 1.0, side );
	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;
}
vec4 sampleBlurred( vec3 direction ) {
	vec3 a = abs( direction );
	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;
	vec3 d = direction / max( max( a.x, a.y ), a.z );
	float side = d[ axis ];
	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;
	float size = float( textureSize( envMap, 0 ).x );
	vec2 p = uv * size - 0.5;
	vec2 i = floor( p );
	vec2 f = p - i;
	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;
	vec2 s0 = 1.0 - s1;
	vec2 q = 1.0 - f;
	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;
	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;
	return mix(
		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),
		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),
		s1.y
	);
}
#endif
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec3 direction = backgroundRotation * vWorldDirection;
		vec4 texColor;
		if ( backgroundBlurriness > 0.0 ) {
			texColor = sampleBlurred( direction );
		} else {
			texColor = textureCube( envMap, direction );
		}
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,ep=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,tp=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,np=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,ip=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,sp=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,rp=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,ap=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,op=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,lp=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,cp=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,hp=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,up=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,dp=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,fp=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,pp=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,mp=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,gp=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,xp=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,_p=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,yp=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,vp=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,Mp=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Sp=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,bp=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Ep=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,Tp=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,wp=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Ap=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,Rp=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Cp=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,dt={alphahash_fragment:Kd,alphahash_pars_fragment:Jd,alphamap_fragment:Qd,alphamap_pars_fragment:jd,alphatest_fragment:ef,alphatest_pars_fragment:tf,aomap_fragment:nf,aomap_pars_fragment:sf,batching_pars_vertex:rf,batching_vertex:af,begin_vertex:of,beginnormal_vertex:lf,bsdfs:cf,iridescence_fragment:hf,bumpmap_pars_fragment:uf,clipping_planes_fragment:df,clipping_planes_pars_fragment:ff,clipping_planes_pars_vertex:pf,clipping_planes_vertex:mf,color_fragment:gf,color_pars_fragment:xf,color_pars_vertex:_f,color_vertex:yf,common:vf,defaultnormal_vertex:Mf,displacementmap_pars_vertex:Sf,displacementmap_vertex:bf,emissivemap_fragment:Ef,emissivemap_pars_fragment:Tf,colorspace_fragment:wf,colorspace_pars_fragment:Af,envmap_fragment:Rf,envmap_common_pars_fragment:Cf,envmap_pars_fragment:Pf,envmap_pars_vertex:If,envmap_physical_pars_fragment:Gf,envmap_vertex:Lf,fog_vertex:Nf,fog_pars_vertex:Df,fog_fragment:Uf,fog_pars_fragment:Of,gradientmap_pars_fragment:Ff,lightmap_pars_fragment:Bf,lights_lambert_fragment:Hf,lights_lambert_pars_fragment:zf,lights_pars_begin:kf,lights_toon_fragment:Vf,lights_toon_pars_fragment:Wf,lights_phong_fragment:Xf,lights_phong_pars_fragment:Yf,lights_physical_fragment:qf,lights_physical_pars_fragment:$f,lights_fragment_begin:Zf,lights_fragment_maps:Kf,lights_fragment_end:Jf,lightprobes_pars_fragment:Qf,logdepthbuf_fragment:jf,logdepthbuf_pars_fragment:e1,logdepthbuf_pars_vertex:t1,logdepthbuf_vertex:n1,map_fragment:i1,map_pars_fragment:s1,map_particle_fragment:r1,map_particle_pars_fragment:a1,metalnessmap_fragment:o1,metalnessmap_pars_fragment:l1,morphinstance_vertex:c1,morphcolor_vertex:h1,morphnormal_vertex:u1,morphtarget_pars_vertex:d1,morphtarget_vertex:f1,normal_fragment_begin:p1,normal_fragment_maps:m1,normal_pars_fragment:g1,normal_pars_vertex:x1,normal_vertex:_1,normalmap_pars_fragment:y1,clearcoat_normal_fragment_begin:v1,clearcoat_normal_fragment_maps:M1,clearcoat_pars_fragment:S1,iridescence_pars_fragment:b1,opaque_fragment:E1,packing:T1,premultiplied_alpha_fragment:w1,project_vertex:A1,dithering_fragment:R1,dithering_pars_fragment:C1,roughnessmap_fragment:P1,roughnessmap_pars_fragment:I1,shadowmap_pars_fragment:L1,shadowmap_pars_vertex:N1,shadowmap_vertex:D1,shadowmask_pars_fragment:U1,skinbase_vertex:O1,skinning_pars_vertex:F1,skinning_vertex:B1,skinnormal_vertex:H1,specularmap_fragment:z1,specularmap_pars_fragment:k1,tonemapping_fragment:G1,tonemapping_pars_fragment:V1,transmission_fragment:W1,transmission_pars_fragment:X1,uv_pars_fragment:Y1,uv_pars_vertex:q1,uv_vertex:$1,worldpos_vertex:Z1,background_vert:K1,background_frag:J1,backgroundCube_vert:Q1,backgroundCube_frag:j1,cube_vert:ep,cube_frag:tp,depth_vert:np,depth_frag:ip,distance_vert:sp,distance_frag:rp,equirect_vert:ap,equirect_frag:op,linedashed_vert:lp,linedashed_frag:cp,meshbasic_vert:hp,meshbasic_frag:up,meshlambert_vert:dp,meshlambert_frag:fp,meshmatcap_vert:pp,meshmatcap_frag:mp,meshnormal_vert:gp,meshnormal_frag:xp,meshphong_vert:_p,meshphong_frag:yp,meshphysical_vert:vp,meshphysical_frag:Mp,meshtoon_vert:Sp,meshtoon_frag:bp,points_vert:Ep,points_frag:Tp,shadow_vert:wp,shadow_frag:Ap,sprite_vert:Rp,sprite_frag:Cp},Yr=class extends Gt{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let n={width:e,height:e,depth:1},s=[n,n,n,n,n,n];this.texture=new cr(s),this._setTextureOptions(t),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},s=new Ge(5,5,5),r=new Bt({name:"CubemapFromEquirect",uniforms:Xi(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:jt,blending:si});r.uniforms.tEquirect.value=t;let a=new be(s,r),o=t.minFilter;return t.minFilter===ai&&(t.minFilter=Qt),new Ms(1,10,this).update(e,a),t.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(e,t=!0,n=!0,s=!0){let r=e.getRenderTarget();for(let a=0;a<6;a++)e.setRenderTarget(this,a),e.clear(t,n,s);e.setRenderTarget(r)}},hl=class{constructor(e,t){this._renderer=e,this._name=t,this._cubeCamera=new Ms(1,10,null),this._boxMesh=new be(new Ge(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(e,t){let n;return e.mapping===ri||e.mapping===Mi?(this._cubemapMaterial===null&&(this._cubemapMaterial=Vu(this._name)),n=this._cubemapMaterial,n.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=Gu(this._name)),n=this._equirectMaterial),n.uniforms.envMap.value=e,this.render(t,0,n),t}render(e,t,n){let s=this._boxMesh,r=this._cubeCamera;s.material=n,r.renderTarget=e,r.activeMipmapLevel=t;let a=e.width>>t;e.viewport.set(0,0,a,a),r.update(this._renderer,s),e.viewport.set(0,0,e.width,e.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=Vu(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=Gu(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(e){this._boxMesh.material=e,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function ul(i,e,t){return new Yr(i,{minFilter:ai,generateMipmaps:e,type:qt,colorSpace:Ks,depthBuffer:t})}function As(i,e,t){return new Bt({name:i,uniforms:e,vertexShader:dt.cube_vert,fragmentShader:t,side:jt,blending:si,depthTest:!1,depthWrite:!1})}function Gu(i){return As(i+"EquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function Vu(i){return As(i+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var Pp=256,Wu=256,Ip=512,Xc=class{constructor(e){this._cubeMapGenerator=new hl(e,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(e,t,n=null){let s=t*9-1,r=(s<0?Math.max(s+1,0):Math.pow(2,s))/64,a=Math.min(Math.max(ol(6/r),16),Pp),o=Math.min(2*a,Wu),l=2/o,c=2/a,h=Math.max(Math.sqrt(Math.max(r*r-c*c/3-l*l/6,0)),.25*c);n!==null&&n.width!==a&&(n.dispose(),n=null),n===null&&(n=ul(a,!1,!1),n.texture.minFilter=Qt);let d=this._getSourceTarget(e);this._blurMaterial===null&&(this._blurMaterial=Lp());let u=this._blurMaterial.uniforms;return u.envMap.value=d.texture,u.falloff.value=-.5/(h*h),u.level.value=Math.log2(d.width/o),u.sourceSize.value=o,u.radius.value=a>16?Math.ceil(4*h/l):0,this._cubeMapGenerator.render(n,0,this._blurMaterial),n}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(e){let t=e.image,s=e.mapping===ri||e.mapping===Mi?t[0].width||t[0].image.width:t.width/8,r=Math.min(Math.max(ol(s),Wu),Ip);return this._sourceTarget!==null&&this._sourceTarget.width!==r&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=ul(r,!0,!1)),this._cubeMapGenerator.fromTexture(e,this._sourceTarget),this._sourceTarget}};function Lp(){return As("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

		#include <common>

		uniform samplerCube envMap;
		uniform float falloff;
		uniform float level;
		uniform int sourceSize;
		uniform int radius;

		varying vec3 vWorldDirection;

		// The texels of a cube map get smaller towards the edges of a face.
		// Taps read a coarser level there, so that they do not skip texels.
		vec3 sampleSource( vec3 tap ) {

			vec3 a = abs( tap );

			float m = max( a.x, max( a.y, a.z ) );

			return textureLod( envMap, tap, m < 1.0 ? level - 2.0 * log2( m ) : level ).rgb;

		}

		void main() {

			vec3 direction = normalize( vWorldDirection );
			float spacing = 2.0 / float( sourceSize );
			vec3 color = vec3( 0.0 );
			float weightSum = 0.0;

			if ( radius > 0 ) {

				vec3 up = abs( direction.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
				vec3 tangent = normalize( cross( up, direction ) );
				vec3 bitangent = cross( direction, tangent );

				// Weight tangent-plane taps by angular Gaussian and solid angle.
				// Uniform bounds prevent loop unrolling.
				int radius2 = radius * radius;

				for ( int i = - radius; i <= radius; i ++ ) {

					int jMax = int( sqrt( float( radius2 - i * i ) + 0.5 ) );
					float ox = float( i ) * spacing;
					vec3 row = direction + ox * tangent;

					for ( int j = 0; j <= jMax; j ++ ) {

						float oy = float( j ) * spacing;
						float r2 = ox * ox + oy * oy;
						float theta = atan( sqrt( r2 ) );
						float invR = inversesqrt( 1.0 + r2 );
						float weight = exp( falloff * theta * theta ) * invR * invR * invR;
						vec3 dy = oy * bitangent;

						color += weight * sampleSource( row + dy );
						weightSum += weight;

						// Mirrored taps share Gaussian and solid angle weights.
						if ( j > 0 ) {

							color += weight * sampleSource( row - dy );
							weightSum += weight;

						}

					}

				}

			} else {

				// Wide blurs pair every texel of the source with its antipode.
				for ( int axis = 0; axis < 3; axis ++ ) {

					for ( int y = 0; y < sourceSize; y ++ ) {

						for ( int x = 0; x < sourceSize; x ++ ) {

							vec2 st = ( vec2( float( x ), float( y ) ) + 0.5 ) * spacing - 1.0;

							vec3 d = axis == 0 ? vec3( 1.0, st ) : axis == 1 ? vec3( st.x, 1.0, st.y ) : vec3( st, 1.0 );
							float r2 = dot( d, d );
							float solidAngle = inversesqrt( r2 * r2 * r2 );
							float theta = acos( clamp( dot( direction, d * inversesqrt( r2 ) ), - 1.0, 1.0 ) );
							float weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, d, level ).rgb;
							weightSum += weight;

							theta = PI - theta;
							weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, - d, level ).rgb;
							weightSum += weight;

						}

					}

				}

			}

			gl_FragColor = vec4( color / weightSum, 1.0 );

		}
	`)}var Ne={common:{diffuse:{value:new ie(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new rt},alphaMap:{value:null},alphaMapTransform:{value:new rt},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new rt}},envmap:{envMap:{value:null},envMapRotation:{value:new rt},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new rt}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new rt}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new rt},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new rt},normalScale:{value:new Ee(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new rt},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new rt}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new rt}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new rt}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new ie(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new ie(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new rt},alphaTest:{value:0},uvTransform:{value:new rt}},sprite:{diffuse:{value:new ie(16777215)},opacity:{value:1},center:{value:new Ee(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new rt},alphaMap:{value:null},alphaMapTransform:{value:new rt},alphaTest:{value:0}}},Zn={basic:{uniforms:sn([Ne.common,Ne.specularmap,Ne.envmap,Ne.aomap,Ne.lightmap,Ne.fog]),vertexShader:dt.meshbasic_vert,fragmentShader:dt.meshbasic_frag},lambert:{uniforms:sn([Ne.common,Ne.specularmap,Ne.envmap,Ne.aomap,Ne.lightmap,Ne.emissivemap,Ne.bumpmap,Ne.normalmap,Ne.displacementmap,Ne.fog,Ne.lights,{emissive:{value:new ie(0)},envMapIntensity:{value:1}}]),vertexShader:dt.meshlambert_vert,fragmentShader:dt.meshlambert_frag},phong:{uniforms:sn([Ne.common,Ne.specularmap,Ne.envmap,Ne.aomap,Ne.lightmap,Ne.emissivemap,Ne.bumpmap,Ne.normalmap,Ne.displacementmap,Ne.fog,Ne.lights,{emissive:{value:new ie(0)},specular:{value:new ie(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:dt.meshphong_vert,fragmentShader:dt.meshphong_frag},standard:{uniforms:sn([Ne.common,Ne.envmap,Ne.aomap,Ne.lightmap,Ne.emissivemap,Ne.bumpmap,Ne.normalmap,Ne.displacementmap,Ne.roughnessmap,Ne.metalnessmap,Ne.fog,Ne.lights,{emissive:{value:new ie(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:dt.meshphysical_vert,fragmentShader:dt.meshphysical_frag},toon:{uniforms:sn([Ne.common,Ne.aomap,Ne.lightmap,Ne.emissivemap,Ne.bumpmap,Ne.normalmap,Ne.displacementmap,Ne.gradientmap,Ne.fog,Ne.lights,{emissive:{value:new ie(0)}}]),vertexShader:dt.meshtoon_vert,fragmentShader:dt.meshtoon_frag},matcap:{uniforms:sn([Ne.common,Ne.bumpmap,Ne.normalmap,Ne.displacementmap,Ne.fog,{matcap:{value:null}}]),vertexShader:dt.meshmatcap_vert,fragmentShader:dt.meshmatcap_frag},points:{uniforms:sn([Ne.points,Ne.fog]),vertexShader:dt.points_vert,fragmentShader:dt.points_frag},dashed:{uniforms:sn([Ne.common,Ne.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:dt.linedashed_vert,fragmentShader:dt.linedashed_frag},depth:{uniforms:sn([Ne.common,Ne.displacementmap]),vertexShader:dt.depth_vert,fragmentShader:dt.depth_frag},normal:{uniforms:sn([Ne.common,Ne.bumpmap,Ne.normalmap,Ne.displacementmap,{opacity:{value:1}}]),vertexShader:dt.meshnormal_vert,fragmentShader:dt.meshnormal_frag},sprite:{uniforms:sn([Ne.sprite,Ne.fog]),vertexShader:dt.sprite_vert,fragmentShader:dt.sprite_frag},background:{uniforms:{uvTransform:{value:new rt},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:dt.background_vert,fragmentShader:dt.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new rt}},vertexShader:dt.backgroundCube_vert,fragmentShader:dt.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:dt.cube_vert,fragmentShader:dt.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:dt.equirect_vert,fragmentShader:dt.equirect_frag},distance:{uniforms:sn([Ne.common,Ne.displacementmap,{referencePosition:{value:new O},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:dt.distance_vert,fragmentShader:dt.distance_frag},shadow:{uniforms:sn([Ne.lights,Ne.fog,{color:{value:new ie(0)},opacity:{value:1}}]),vertexShader:dt.shadow_vert,fragmentShader:dt.shadow_frag}};Zn.physical={uniforms:sn([Zn.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new rt},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new rt},clearcoatNormalScale:{value:new Ee(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new rt},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new rt},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new rt},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new rt},sheen:{value:0},sheenColor:{value:new ie(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new rt},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new rt},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new rt},transmissionSamplerSize:{value:new Ee},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new rt},attenuationDistance:{value:0},attenuationColor:{value:new ie(0)},specularColor:{value:new ie(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new rt},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new rt},anisotropyVector:{value:new Ee},anisotropyMap:{value:null},anisotropyMapTransform:{value:new rt}}]),vertexShader:dt.meshphysical_vert,fragmentShader:dt.meshphysical_frag};var ll={r:0,b:0,g:0},Np=new At,h0=new rt;h0.set(-1,0,0,0,1,0,0,0,1);function Dp(i,e,t,n,s,r){let a=new ie(0),o=s===!0?0:1,l,c,h=null,d=0,u=null,f=new WeakMap,m=null;function _(w){let T=w.isScene===!0?w.background:null;if(T&&T.isTexture){let x=T.mapping;(x===ri||x===Mi||x===Vi||x===Fr)&&w.backgroundBlurriness>0&&T.isPMREMTexture===!1?T=p(w):T=e.get(T)}return T}function p(w){let T=w.background,x=f.get(w);x===void 0&&(x={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){x.texture.removeEventListener("dispose",x.onTextureDispose),x.texture=null,x.renderTarget.dispose(),x.renderTarget=null}},f.set(w,x));let E=w.backgroundBlurriness;if(x.texture!==T||x.version!==T.pmremVersion||x.blurriness!==E){let I=T.image;if(!(I&&(T.isCubeTexture===!0?I.length===6&&I.includes(void 0)===!1:I.height>0)))return null;m===null&&(m=new Xc(i)),x.renderTarget=m.fromTexture(T,E,x.renderTarget),x.texture!==T&&(x.texture!==null&&x.texture.removeEventListener("dispose",x.onTextureDispose),T.addEventListener("dispose",x.onTextureDispose),x.texture=T),x.version=T.pmremVersion,x.blurriness=E}return x.renderTarget.texture}function g(w){let T=!1,x=_(w);x===null?S(a,o):x&&x.isColor&&(S(x,1),T=!0);let E=i.xr.getEnvironmentBlendMode();E==="additive"?t.buffers.color.setClear(0,0,0,1,r):E==="alpha-blend"&&t.buffers.color.setClear(0,0,0,0,r),(i.autoClear||T)&&(t.buffers.depth.setTest(!0),t.buffers.depth.setMask(!0),t.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function y(w,T){let x=_(T);x&&x.isCubeTexture?(c===void 0&&(c=new be(new Ge(1,1,1),new Bt({name:"BackgroundCubeMaterial",uniforms:Xi(Zn.backgroundCube.uniforms),vertexShader:Zn.backgroundCube.vertexShader,fragmentShader:Zn.backgroundCube.fragmentShader,side:jt,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),c.geometry.deleteAttribute("uv"),c.onBeforeRender=function(E,I,R){this.matrixWorld.copyPosition(R.matrixWorld)},Object.defineProperty(c.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(c)),c.material.uniforms.envMap.value=x,c.material.uniforms.backgroundBlurriness.value=T.backgroundBlurriness,c.material.uniforms.backgroundIntensity.value=T.backgroundIntensity,c.material.uniforms.backgroundRotation.value.setFromMatrix4(Np.makeRotationFromEuler(T.backgroundRotation)).transpose(),x.isRenderTargetTexture===!1&&c.material.uniforms.backgroundRotation.value.premultiply(h0),c.material.toneMapped=_t.getTransfer(x.colorSpace)!==wt,(h!==x||d!==x.version||u!==i.toneMapping)&&(c.material.needsUpdate=!0,h=x,d=x.version,u=i.toneMapping),c.layers.enableAll(),w.unshift(c,c.geometry,c.material,0,0,null)):x&&x.isTexture&&(l===void 0&&(l=new be(new Pt(2,2),new Bt({name:"BackgroundMaterial",uniforms:Xi(Zn.background.uniforms),vertexShader:Zn.background.vertexShader,fragmentShader:Zn.background.fragmentShader,side:yi,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),Object.defineProperty(l.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(l)),l.material.uniforms.t2D.value=x,l.material.uniforms.backgroundIntensity.value=T.backgroundIntensity,l.material.toneMapped=_t.getTransfer(x.colorSpace)!==wt,x.matrixAutoUpdate===!0&&x.updateMatrix(),l.material.uniforms.uvTransform.value.copy(x.matrix),(h!==x||d!==x.version||u!==i.toneMapping)&&(l.material.needsUpdate=!0,h=x,d=x.version,u=i.toneMapping),l.layers.enableAll(),w.unshift(l,l.geometry,l.material,0,0,null))}function S(w,T){w.getRGB(ll,Hc(i)),t.buffers.color.setClear(ll.r,ll.g,ll.b,T,r)}function v(){c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),f=new WeakMap,m!==null&&(m.dispose(),m=null)}return{getClearColor:function(){return a},setClearColor:function(w,T=1){a.set(w),o=T,S(a,o)},getClearAlpha:function(){return o},setClearAlpha:function(w){o=w,S(a,o)},render:g,addToRenderList:y,dispose:v}}function Up(i,e){let t=i.getParameter(i.MAX_VERTEX_ATTRIBS),n={},s=u(null),r=s,a=!1;function o(L,D,U,B,V){let J=!1,G=d(L,B,U,D);r!==G&&(r=G,c(r.object)),J=f(L,B,U,V),J&&m(L,B,U,V),V!==null&&e.update(V,i.ELEMENT_ARRAY_BUFFER),(J||a)&&(a=!1,v(L,D,U,B),V!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,e.get(V).buffer))}function l(){return i.createVertexArray()}function c(L){return i.bindVertexArray(L)}function h(L){return i.deleteVertexArray(L)}function d(L,D,U,B){let V=B.wireframe===!0,J=n[D.id];J===void 0&&(J={},n[D.id]=J);let G=L.isInstancedMesh===!0?L.id:0,z=J[G];z===void 0&&(z={},J[G]=z);let q=z[U.id];q===void 0&&(q={},z[U.id]=q);let Q=q[V];return Q===void 0&&(Q=u(l()),q[V]=Q),Q}function u(L){let D=[],U=[],B=[];for(let V=0;V<t;V++)D[V]=0,U[V]=0,B[V]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:D,enabledAttributes:U,attributeDivisors:B,object:L,attributes:{},index:null}}function f(L,D,U,B){let V=r.attributes,J=D.attributes,G=0,z=U.getAttributes();for(let q in z)if(z[q].location>=0){let k=V[q],he=J[q];if(he===void 0&&(q==="instanceMatrix"&&L.instanceMatrix&&(he=L.instanceMatrix),q==="instanceColor"&&L.instanceColor&&(he=L.instanceColor)),k===void 0||k.attribute!==he||he&&k.data!==he.data)return!0;G++}return r.attributesNum!==G||r.index!==B}function m(L,D,U,B){let V={},J=D.attributes,G=0,z=U.getAttributes();for(let q in z)if(z[q].location>=0){let k=J[q];k===void 0&&(q==="instanceMatrix"&&L.instanceMatrix&&(k=L.instanceMatrix),q==="instanceColor"&&L.instanceColor&&(k=L.instanceColor));let he={};he.attribute=k,k&&k.data&&(he.data=k.data),V[q]=he,G++}r.attributes=V,r.attributesNum=G,r.index=B}function _(){let L=r.newAttributes;for(let D=0,U=L.length;D<U;D++)L[D]=0}function p(L){g(L,0)}function g(L,D){let U=r.newAttributes,B=r.enabledAttributes,V=r.attributeDivisors;U[L]=1,B[L]===0&&(i.enableVertexAttribArray(L),B[L]=1),V[L]!==D&&(i.vertexAttribDivisor(L,D),V[L]=D)}function y(){let L=r.newAttributes,D=r.enabledAttributes;for(let U=0,B=D.length;U<B;U++)D[U]!==L[U]&&(i.disableVertexAttribArray(U),D[U]=0)}function S(L,D,U,B,V,J,G){G===!0?i.vertexAttribIPointer(L,D,U,V,J):i.vertexAttribPointer(L,D,U,B,V,J)}function v(L,D,U,B){_();let V=B.attributes,J=U.getAttributes(),G=D.defaultAttributeValues;for(let z in J){let q=J[z];if(q.location>=0){let Q=V[z];if(Q===void 0&&(z==="instanceMatrix"&&L.instanceMatrix&&(Q=L.instanceMatrix),z==="instanceColor"&&L.instanceColor&&(Q=L.instanceColor)),Q!==void 0){let k=Q.normalized,he=Q.itemSize,W=e.get(Q);if(W===void 0)continue;let H=W.buffer,ne=W.type,de=W.bytesPerElement,ce=ne===i.INT||ne===i.UNSIGNED_INT||Q.gpuType===bo;if(Q.isInterleavedBufferAttribute){let se=Q.data,Se=se.isInterleavedBuffer===!0?se.stride:se.itemSize,qe=Q.offset;if(se.isInstancedInterleavedBuffer||se.isInstancedBufferAttribute){for(let _e=0;_e<q.locationSize;_e++)g(q.location+_e,se.meshPerAttribute);L.isInstancedMesh!==!0&&B._maxInstanceCount===void 0&&(B._maxInstanceCount=se.meshPerAttribute*se.count)}else for(let _e=0;_e<q.locationSize;_e++)p(q.location+_e);i.bindBuffer(i.ARRAY_BUFFER,H);for(let _e=0;_e<q.locationSize;_e++)S(q.location+_e,he/q.locationSize,ne,k,Se*de,(qe+he/q.locationSize*_e)*de,ce)}else{if(Q.isInstancedBufferAttribute){for(let se=0;se<q.locationSize;se++)g(q.location+se,Q.meshPerAttribute);L.isInstancedMesh!==!0&&B._maxInstanceCount===void 0&&(B._maxInstanceCount=Q.meshPerAttribute*Q.count)}else for(let se=0;se<q.locationSize;se++)p(q.location+se);i.bindBuffer(i.ARRAY_BUFFER,H);for(let se=0;se<q.locationSize;se++)S(q.location+se,he/q.locationSize,ne,k,he*de,he/q.locationSize*se*de,ce)}}else if(G!==void 0){let k=G[z];if(k!==void 0)switch(k.length){case 2:i.vertexAttrib2fv(q.location,k);break;case 3:i.vertexAttrib3fv(q.location,k);break;case 4:i.vertexAttrib4fv(q.location,k);break;default:i.vertexAttrib1fv(q.location,k)}}}}y()}function w(){I();for(let L in n){let D=n[L];for(let U in D){let B=D[U];for(let V in B){let J=B[V];for(let G in J)h(J[G].object),delete J[G];delete B[V]}}delete n[L]}}function T(L){if(n[L.id]===void 0)return;let D=n[L.id];for(let U in D){let B=D[U];for(let V in B){let J=B[V];for(let G in J)h(J[G].object),delete J[G];delete B[V]}}delete n[L.id]}function x(L){for(let D in n){let U=n[D];for(let B in U){let V=U[B];if(V[L.id]===void 0)continue;let J=V[L.id];for(let G in J)h(J[G].object),delete J[G];delete V[L.id]}}}function E(L){for(let D in n){let U=n[D],B=L.isInstancedMesh===!0?L.id:0,V=U[B];if(V!==void 0){for(let J in V){let G=V[J];for(let z in G)h(G[z].object),delete G[z];delete V[J]}delete U[B],Object.keys(U).length===0&&delete n[D]}}}function I(){R(),a=!0,r!==s&&(r=s,c(r.object))}function R(){s.geometry=null,s.program=null,s.wireframe=!1}return{setup:o,reset:I,resetDefaultState:R,dispose:w,releaseStatesOfGeometry:T,releaseStatesOfObject:E,releaseStatesOfProgram:x,initAttributes:_,enableAttribute:p,disableUnusedAttributes:y}}function Op(i,e,t){let n;function s(l){n=l}function r(l,c){i.drawArrays(n,l,c),t.update(c,n,1)}function a(l,c,h){h!==0&&(i.drawArraysInstanced(n,l,c,h),t.update(c,n,h))}function o(l,c,h){if(h===0)return;e.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,l,0,c,0,h);let u=0;for(let f=0;f<h;f++)u+=c[f];t.update(u,n,1)}this.setMode=s,this.render=r,this.renderInstances=a,this.renderMultiDraw=o}function Fp(i,e,t,n){let s;function r(){if(s!==void 0)return s;if(e.has("EXT_texture_filter_anisotropic")===!0){let x=e.get("EXT_texture_filter_anisotropic");s=i.getParameter(x.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else s=0;return s}function a(x){return!(x!==Pn&&n.convert(x)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(x){let E=x===qt&&(e.has("EXT_color_buffer_half_float")||e.has("EXT_color_buffer_float"));return!(x!==cn&&x!==mn&&!E&&n.convert(x)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE))}function l(x){if(x==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";x="mediump"}return x==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let c=t.precision!==void 0?t.precision:"highp",h=l(c);h!==c&&(Je("WebGLRenderer:",c,"not supported, using",h,"instead."),c=h);let d=t.reversedDepthBuffer===!0&&e.has("EXT_clip_control"),u=t.logarithmicDepthBuffer===!0&&d===!1;t.reversedDepthBuffer===!0&&d===!1&&Je("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),t.logarithmicDepthBuffer===!0&&d===!0&&Je("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let f=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),m=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),_=i.getParameter(i.MAX_TEXTURE_SIZE),p=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),g=i.getParameter(i.MAX_VERTEX_ATTRIBS),y=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),S=i.getParameter(i.MAX_VARYING_VECTORS),v=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),w=i.getParameter(i.MAX_SAMPLES),T=i.getParameter(i.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:l,textureFormatReadable:a,textureTypeReadable:o,precision:c,logarithmicDepthBuffer:u,reversedDepthBuffer:d,maxTextures:f,maxVertexTextures:m,maxTextureSize:_,maxCubemapSize:p,maxAttributes:g,maxVertexUniforms:y,maxVaryings:S,maxFragmentUniforms:v,maxSamples:w,samples:T}}function Bp(i){let e=this,t=null,n=0,s=!1,r=!1,a=new An,o=new rt,l={value:null,needsUpdate:!1};this.uniform=l,this.numPlanes=0,this.numIntersection=0,this.init=function(d,u){let f=d.length!==0||u||n!==0||s;return s=u,n=d.length,f},this.beginShadows=function(){r=!0,h(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(d,u){t=h(d,u,0)},this.setState=function(d,u,f){let m=d.clippingPlanes,_=d.clipIntersection,p=d.clipShadows,g=i.get(d);if(!s||m===null||m.length===0||r&&!p)r?h(null):c();else{let y=r?0:n,S=y*4,v=g.clippingState||null;l.value=v,v=h(m,u,S,f);for(let w=0;w!==S;++w)v[w]=t[w];g.clippingState=v,this.numIntersection=_?this.numPlanes:0,this.numPlanes+=y}};function c(){l.value!==t&&(l.value=t,l.needsUpdate=n>0),e.numPlanes=n,e.numIntersection=0}function h(d,u,f,m){let _=d!==null?d.length:0,p=null;if(_!==0){if(p=l.value,m!==!0||p===null){let g=f+_*4,y=u.matrixWorldInverse;o.getNormalMatrix(y),(p===null||p.length<g)&&(p=new Float32Array(g));for(let S=0,v=f;S!==_;++S,v+=4)a.copy(d[S]).applyMatrix4(y,o),a.normal.toArray(p,v),p[v+3]=a.constant}l.value=p,l.needsUpdate=!0}return e.numPlanes=_,e.numIntersection=0,p}}var Xu=256,Hp=3,zp=20,u0=256,d0=16,kp=3,Gp=new O,Vp=new ie,ws=class i{constructor(e){this._renderer=e,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new hl(e,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(e,t=0,n=.1,s=100,r={}){let{size:a=256,position:o=Gp}=r,l=this._renderer;this._setSize(a);let c=this._allocateTarget(),h=this._getSourceTarget(!0);t>0&&(h.texture.mipmapsAutoUpdate=!1);let d=l.autoClear,u=l.autoClearColor,f=l.autoClearDepth,m=l.autoClearStencil,_=e.background;l.autoClear=!0,l.autoClearColor=!0,l.autoClearDepth=!0,l.autoClearStencil=!0,_===null&&(e.background=l.getClearColor(Vp));let p=new Ms(n,s,h);return p.position.copy(o),p.update(l,e),l.autoClear=d,l.autoClearColor=u,l.autoClearDepth=f,l.autoClearStencil=m,e.background=_,t>0&&(h.texture.mipmapsAutoUpdate=!0,this._blur(c,t)),this._applyPMREM(c),c}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(e,t){return t>0?1-Math.sqrt(1-e/t):0}_setSize(e){this._cubeSize=Math.max(Xu,ol(e))}_fromTexture(e,t){e.mapping===ri||e.mapping===Mi?this._setSize(e.image.length===0?Xu:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4);let n=t||this._allocateTarget();return this._cubeMapGenerator.fromTexture(e,this._getSourceTarget()),this._applyPMREM(n),n}_allocateTarget(){let e=this._cubeSize,t=ul(e,!1,!1),n=Math.log2(e)-Hp;for(let s=0;s<=n;s++)t.texture.mipmaps.push({width:e>>s,height:e>>s});return t.texture.name="PMREM",t.texture.isPMREMTexture=!0,t}_getSourceTarget(e=!1){let t=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==t||e&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=ul(t,!0,e)),this._sourceTarget}_applyPMREM(e){this._ggxMaterial===null&&(this._ggxMaterial=Wp(),this._integrationMaterial=Xp());let t=this._cubeSize,n=e.texture.mipmaps.length-1,s=this._ggxMaterial.uniforms;s.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(t/d0);for(let a=0;a<=n;a++){let o=i.lodToRoughness(a,n);if(a>n-kp)r.roughness.value=o,this._cubeMapGenerator.render(e,a,this._integrationMaterial);else{let l=o>0?Math.log2(t)+.5*Math.log2(6/(u0*Math.pow(o,4)))+.5:0;s.roughness.value=o,s.lodBias.value=l,this._cubeMapGenerator.render(e,a,this._ggxMaterial)}}}_blur(e,t){this._blurMaterial===null&&(this._blurMaterial=Yp());let n=this._blurMaterial,s=n.uniforms,r=this._sourceTarget;s.sigma.value=Math.min(t,Math.PI)/Math.SQRT2,s.envMap.value=r.texture,this._cubeMapGenerator.render(e,0,n),s.envMap.value=e.texture,this._cubeMapGenerator.render(r,0,n)}};function Wp(){return As("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${u0}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function Xp(){return As("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:d0}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function Yp(){return As("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${zp}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function qp(i){let e=new WeakMap,t=new WeakMap,n=null;function s(u,f=!1){return u==null?null:f?a(u):r(u)}function r(u){if(u&&u.isTexture){let f=u.mapping;if(f===Vi||f===Fr)if(e.has(u)){let m=e.get(u).texture;return o(m,u.mapping)}else{let m=u.image;if(m&&m.height>0){let _=new Yr(m.height);return _.fromEquirectangularTexture(i,u),e.set(u,_),u.addEventListener("dispose",c),o(_.texture,u.mapping)}else return null}}return u}function a(u){if(u&&u.isTexture&&u.isPMREMTexture!==!0){let f=u.mapping,m=f===Vi||f===Fr,_=f===ri||f===Mi;if(m||_){let p=t.get(u),g=p!==void 0?p.texture.pmremVersion:0;if(u.isRenderTargetTexture&&u.pmremVersion!==g)return n===null&&(n=new ws(i)),p=m?n.fromEquirectangular(u,p):n.fromCubemap(u,p),p.texture.pmremVersion=u.pmremVersion,t.set(u,p),p.texture;if(p!==void 0)return p.texture;{let y=u.image;return m&&y&&y.height>0||_&&y&&l(y)?(n===null&&(n=new ws(i)),p=m?n.fromEquirectangular(u):n.fromCubemap(u),p.texture.pmremVersion=u.pmremVersion,t.set(u,p),u.addEventListener("dispose",h),p.texture):null}}}return u}function o(u,f){return f===Vi?u.mapping=ri:f===Fr&&(u.mapping=Mi),u}function l(u){let f=0,m=6;for(let _=0;_<m;_++)u[_]!==void 0&&f++;return f===m}function c(u){let f=u.target;f.removeEventListener("dispose",c);let m=e.get(f);m!==void 0&&(e.delete(f),m.dispose())}function h(u){let f=u.target;f.removeEventListener("dispose",h);let m=t.get(f);m!==void 0&&(t.delete(f),m.dispose())}function d(){e=new WeakMap,t=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:s,dispose:d}}function $p(i){let e={};function t(n){if(e[n]!==void 0)return e[n];let s=i.getExtension(n);return e[n]=s,s}return{has:function(n){return t(n)!==null},init:function(){t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance"),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture"),t("WEBGL_render_shared_exponent")},get:function(n){let s=t(n);return s===null&&yn("WebGLRenderer: "+n+" extension not supported."),s}}}function Zp(i,e,t,n){let s={},r=new WeakMap,a=new FinalizationRegistry(m=>delete s[m]);function o(m){l(m.target)}function l(m){m.index!==null&&e.remove(m.index);for(let p in m.attributes)e.remove(m.attributes[p]);m.removeEventListener("dispose",o),delete s[m.id],a.unregister(m);let _=r.get(m);_&&(e.remove(_),r.delete(m)),n.releaseStatesOfGeometry(m),m.isInstancedBufferGeometry===!0&&delete m._maxInstanceCount,t.memory.geometries--}function c(m,_){return s[_.id]!==void 0||(_.addEventListener("dispose",o),s[_.id]=new WeakRef(_),a.register(_,_.id,_),t.memory.geometries++),_}function h(m){let _=m.attributes;for(let p in _)e.update(_[p],i.ARRAY_BUFFER)}function d(m){let _=m.index,p=m.attributes.position,g=0;if(p===void 0)return;let y=_!==null?_.count:p.count-1,S=p.count>=65535?rr:sr,v=new S(Math.ceil(y/3)*6,1),w=v.array;if(_!==null){let x=_.array;g=_.version;for(let E=0,I=0;E<y;E+=3){let R=x[E+0],L=x[E+1],D=x[E+2];w[I++]=R,w[I++]=L,w[I++]=L,w[I++]=D,w[I++]=D,w[I++]=R}}else{g=p.version;for(let x=0,E=0;x<y;x+=3){let I=x+0,R=x+1,L=x+2;w[E++]=I,w[E++]=R,w[E++]=R,w[E++]=L,w[E++]=L,w[E++]=I}}v.version=g;let T=r.get(m);T&&e.remove(T),r.set(m,v)}function u(m){let _=r.get(m);if(_){let p=m.index;p!==null&&_.version<p.version&&d(m)}else d(m);return r.get(m)}function f(){for(let m in s){let _=s[m].deref();_!==void 0&&l(_)}}return{get:c,update:h,getWireframeAttribute:u,dispose:f}}function Kp(i,e,t){let n;function s(d){n=d}let r,a;function o(d){r=d.type,a=d.bytesPerElement}function l(d,u){i.drawElements(n,u,r,d*a),t.update(u,n,1)}function c(d,u,f){f!==0&&(i.drawElementsInstanced(n,u,r,d*a,f),t.update(u,n,f))}function h(d,u,f){if(f===0)return;e.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,u,0,r,d,0,f);let _=0;for(let p=0;p<f;p++)_+=u[p];t.update(_,n,1)}this.setMode=s,this.setIndex=o,this.render=l,this.renderInstances=c,this.renderMultiDraw=h}function Jp(i){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,a,o){switch(t.calls++,a){case i.TRIANGLES:t.triangles+=o*(r/3);break;case i.LINES:t.lines+=o*(r/2);break;case i.LINE_STRIP:t.lines+=o*(r-1);break;case i.LINE_LOOP:t.lines+=o*r;break;case i.POINTS:t.points+=o*r;break;default:et("WebGLInfo: Unknown draw mode:",a);break}}function s(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:s,update:n}}function Qp(i,e,t){let n=new WeakMap,s=new Dt;function r(a,o,l){let c=a.morphTargetInfluences,h=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,d=h!==void 0?h.length:0,u=n.get(o);if(u===void 0||u.count!==d){let I=function(){x.dispose(),n.delete(o),o.removeEventListener("dispose",I)};u!==void 0&&u.texture.dispose();let f=o.morphAttributes.position!==void 0,m=o.morphAttributes.normal!==void 0,_=o.morphAttributes.color!==void 0,p=o.morphAttributes.position||[],g=o.morphAttributes.normal||[],y=o.morphAttributes.color||[],S=0;f===!0&&(S=1),m===!0&&(S=2),_===!0&&(S=3);let v=o.attributes.position.count*S,w=1;v>e.maxTextureSize&&(w=Math.ceil(v/e.maxTextureSize),v=e.maxTextureSize);let T=new Float32Array(v*w*4*d),x=new js(T,v,w,d);x.type=mn,x.needsUpdate=!0;let E=S*4;for(let R=0;R<d;R++){let L=p[R],D=g[R],U=y[R],B=v*w*4*R;for(let V=0;V<L.count;V++){let J=V*E;f===!0&&(s.fromBufferAttribute(L,V),T[B+J+0]=s.x,T[B+J+1]=s.y,T[B+J+2]=s.z,T[B+J+3]=0),m===!0&&(s.fromBufferAttribute(D,V),T[B+J+4]=s.x,T[B+J+5]=s.y,T[B+J+6]=s.z,T[B+J+7]=0),_===!0&&(s.fromBufferAttribute(U,V),T[B+J+8]=s.x,T[B+J+9]=s.y,T[B+J+10]=s.z,T[B+J+11]=U.itemSize===4?s.w:1)}}u={count:d,texture:x,size:new Ee(v,w)},n.set(o,u),o.addEventListener("dispose",I)}if(a.isInstancedMesh===!0&&a.morphTexture!==null)l.getUniforms().setValue(i,"morphTexture",a.morphTexture,t);else{let f=0;for(let _=0;_<c.length;_++)f+=c[_];let m=o.morphTargetsRelative?1:1-f;l.getUniforms().setValue(i,"morphTargetBaseInfluence",m),l.getUniforms().setValue(i,"morphTargetInfluences",c)}l.getUniforms().setValue(i,"morphTargetsTexture",u.texture,t),l.getUniforms().setValue(i,"morphTargetsTextureSize",u.size)}return{update:r}}function jp(i,e,t,n,s){let r=new WeakMap;function a(c){let h=s.render.frame,d=c.geometry,u=e.get(c,d);if(r.get(u)!==h&&(e.update(u),r.set(u,h)),c.isInstancedMesh&&(c.hasEventListener("dispose",l)===!1&&c.addEventListener("dispose",l),r.get(c)!==h&&(t.update(c.instanceMatrix,i.ARRAY_BUFFER),c.instanceColor!==null&&t.update(c.instanceColor,i.ARRAY_BUFFER),r.set(c,h))),c.isSkinnedMesh){let f=c.skeleton;r.get(f)!==h&&(f.update(),r.set(f,h))}return u}function o(){r=new WeakMap}function l(c){let h=c.target;h.removeEventListener("dispose",l),n.releaseStatesOfObject(h),t.remove(h.instanceMatrix),h.instanceColor!==null&&t.remove(h.instanceColor)}return{update:a,dispose:o}}var e2={[Ir]:"LINEAR_TONE_MAPPING",[Lr]:"REINHARD_TONE_MAPPING",[Nr]:"CINEON_TONE_MAPPING",[Gi]:"ACES_FILMIC_TONE_MAPPING",[Ur]:"AGX_TONE_MAPPING",[Or]:"NEUTRAL_TONE_MAPPING",[Dr]:"CUSTOM_TONE_MAPPING"};function t2(i,e,t,n,s,r){let a=new Gt(e,t,{type:i,depthBuffer:s,stencilBuffer:r,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),o=null,l=null,c=null,h=new bt;h.setAttribute("position",new ut([-1,3,0,-1,-1,0,3,-1,0],3)),h.setAttribute("uv",new ut([0,2,0,0,2,0],2));let d=new vs({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),u=new be(h,d),f=new zi(-1,1,1,-1,0,1),m=null,_=null,p=!1,g,y=null,S=[],v=!1,w=performance.now();this.setSize=function(T,x){a.setSize(T,x),o!==null&&o.setSize(T,x),l!==null&&l.setSize(T,x);for(let E=0;E<S.length;E++){let I=S[E];I.setSize&&I.setSize(T,x)}},this.setEffects=function(T){S=T,v=S.length>0&&S[0].isRenderPass===!0;let x=a.width,E=a.height;S.length>0&&o===null&&(o=new Gt(x,E,{type:qt,depthBuffer:!1,stencilBuffer:!1}),l=new Gt(x,E,{type:qt,depthBuffer:!1,stencilBuffer:!1}));let I=s===!0&&S.some(R=>R.needsDepthTexture===!0);I!==(a.depthTexture!==null)&&(I===!0&&c===null&&(c=new ii(x,E),r===!0&&(c.format=qn,c.type=Wi)),a.dispose(),a.depthTexture=I?c:null,a.resolveDepthBuffer=I,a.storeMultisampledDepthBuffer=I);for(let R=0;R<S.length;R++){let L=S[R];L.setSize&&L.setSize(x,E),I&&L.needsDepthTexture===!0&&L.setDepthTexture&&L.setDepthTexture(c)}},this.begin=function(T,x){if(p||T.toneMapping===Yn&&S.length===0)return!1;if(y=x,x!==null){let E=x.width,I=x.height;(a.width!==E||a.height!==I)&&this.setSize(E,I)}return v===!1&&T.setRenderTarget(a),g=T.toneMapping,T.toneMapping=Yn,!0},this.hasRenderPass=function(){return v},this.end=function(T){T.toneMapping=g,p=!0;let x=performance.now(),E=(x-w)/1e3;w=x;let I=a,R=o;for(let L=0;L<S.length;L++){let D=S[L];D.enabled!==!1&&(D.render(T,R,I,E),D.needsSwap!==!1&&(I=R,R=R===o?l:o))}if(m!==T.outputColorSpace||_!==T.toneMapping){m=T.outputColorSpace,_=T.toneMapping,d.defines={},_t.getTransfer(m)===wt&&(d.defines.SRGB_TRANSFER="");let L=e2[_];L&&(d.defines[L]=""),d.needsUpdate=!0}d.uniforms.tDiffuse.value=I.texture,T.setRenderTarget(y),T.render(u,f),y=null,p=!1},this.isCompositing=function(){return p},this.dispose=function(){a.dispose(),o!==null&&o.dispose(),l!==null&&l.dispose(),c!==null&&c.dispose(),h.dispose(),d.dispose()}}var f0=new an,p0=new ii(1,1),m0=new hr(1),g0=new js,x0=new $a,_0=new cr,Yu=[],qu=[],$u=new Float32Array(16),Zu=new Float32Array(9),Ku=new Float32Array(4);function Rs(i,e,t){let n=i[0];if(n<=0||n>0)return i;let s=e*t,r=Yu[s];if(r===void 0&&(r=new Float32Array(s),Yu[s]=r),e!==0){n.toArray(r,0);for(let a=1,o=0;a!==e;++a)o+=t,i[a].toArray(r,o)}return r}function $t(i,e){if(i.length!==e.length)return!1;for(let t=0,n=i.length;t<n;t++)if(i[t]!==e[t])return!1;return!0}function Zt(i,e){for(let t=0,n=e.length;t<n;t++)i[t]=e[t]}function fl(i,e){let t=qu[e];t===void 0&&(t=new Int32Array(e),qu[e]=t);for(let n=0;n!==e;++n)t[n]=i.allocateTextureUnit();return t}function n2(i,e){let t=this.cache;t[0]!==e&&(i.uniform1f(this.addr,e),t[0]=e)}function i2(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if($t(t,e))return;i.uniform2fv(this.addr,e),Zt(t,e)}}function s2(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(i.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if($t(t,e))return;i.uniform3fv(this.addr,e),Zt(t,e)}}function r2(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if($t(t,e))return;i.uniform4fv(this.addr,e),Zt(t,e)}}function a2(i,e){let t=this.cache,n=e.elements;if(n===void 0){if($t(t,e))return;i.uniformMatrix2fv(this.addr,!1,e),Zt(t,e)}else{if($t(t,n))return;Ku.set(n),i.uniformMatrix2fv(this.addr,!1,Ku),Zt(t,n)}}function o2(i,e){let t=this.cache,n=e.elements;if(n===void 0){if($t(t,e))return;i.uniformMatrix3fv(this.addr,!1,e),Zt(t,e)}else{if($t(t,n))return;Zu.set(n),i.uniformMatrix3fv(this.addr,!1,Zu),Zt(t,n)}}function l2(i,e){let t=this.cache,n=e.elements;if(n===void 0){if($t(t,e))return;i.uniformMatrix4fv(this.addr,!1,e),Zt(t,e)}else{if($t(t,n))return;$u.set(n),i.uniformMatrix4fv(this.addr,!1,$u),Zt(t,n)}}function c2(i,e){let t=this.cache;e=Number(e),t[0]!==e&&(i.uniform1i(this.addr,e),t[0]=e)}function h2(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if($t(t,e))return;i.uniform2iv(this.addr,e),Zt(t,e)}}function u2(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if($t(t,e))return;i.uniform3iv(this.addr,e),Zt(t,e)}}function d2(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if($t(t,e))return;i.uniform4iv(this.addr,e),Zt(t,e)}}function f2(i,e){let t=this.cache;t[0]!==e&&(i.uniform1ui(this.addr,e),t[0]=e)}function p2(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if($t(t,e))return;i.uniform2uiv(this.addr,e),Zt(t,e)}}function m2(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if($t(t,e))return;i.uniform3uiv(this.addr,e),Zt(t,e)}}function g2(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if($t(t,e))return;i.uniform4uiv(this.addr,e),Zt(t,e)}}function pl(i){return i.version===0&&(i.compareFunction=Nc,i.needsUpdate=!0),i}function x2(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_2D_SHADOW?r=pl(p0):r=f0,t.setTexture2D(e||r,s)}function _2(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTexture3D(e||x0,s)}function y2(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_CUBE_SHADOW?r=pl(m0):r=_0,t.setTextureCube(e||r,s)}function v2(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTexture2DArray(e||g0,s)}function M2(i){switch(i){case 5126:return n2;case 35664:return i2;case 35665:return s2;case 35666:return r2;case 35674:return a2;case 35675:return o2;case 35676:return l2;case 5124:case 35670:return c2;case 35667:case 35671:return h2;case 35668:case 35672:return u2;case 35669:case 35673:return d2;case 5125:return f2;case 36294:return p2;case 36295:return m2;case 36296:return g2;case 35678:case 36198:case 36298:case 36306:case 35682:return x2;case 35679:case 36299:case 36307:return _2;case 35680:case 36300:case 36308:case 36293:return y2;case 36289:case 36303:case 36311:case 36292:return v2}}function S2(i,e){i.uniform1fv(this.addr,e)}function b2(i,e){let t=Rs(e,this.size,2);i.uniform2fv(this.addr,t)}function E2(i,e){let t=Rs(e,this.size,3);i.uniform3fv(this.addr,t)}function T2(i,e){let t=Rs(e,this.size,4);i.uniform4fv(this.addr,t)}function w2(i,e){let t=Rs(e,this.size,4);i.uniformMatrix2fv(this.addr,!1,t)}function A2(i,e){let t=Rs(e,this.size,9);i.uniformMatrix3fv(this.addr,!1,t)}function R2(i,e){let t=Rs(e,this.size,16);i.uniformMatrix4fv(this.addr,!1,t)}function C2(i,e){i.uniform1iv(this.addr,e)}function P2(i,e){i.uniform2iv(this.addr,e)}function I2(i,e){i.uniform3iv(this.addr,e)}function L2(i,e){i.uniform4iv(this.addr,e)}function N2(i,e){i.uniform1uiv(this.addr,e)}function D2(i,e){i.uniform2uiv(this.addr,e)}function U2(i,e){i.uniform3uiv(this.addr,e)}function O2(i,e){i.uniform4uiv(this.addr,e)}function F2(i,e,t){let n=this.cache,s=e.length,r=fl(t,s);$t(n,r)||(i.uniform1iv(this.addr,r),Zt(n,r));let a;this.type===i.SAMPLER_2D_SHADOW?a=pl(p0):a=f0;for(let o=0;o!==s;++o)t.setTexture2D(e[o]||a,r[o])}function B2(i,e,t){let n=this.cache,s=e.length,r=fl(t,s);$t(n,r)||(i.uniform1iv(this.addr,r),Zt(n,r));for(let a=0;a!==s;++a)t.setTexture3D(e[a]||x0,r[a])}function H2(i,e,t){let n=this.cache,s=e.length,r=fl(t,s);$t(n,r)||(i.uniform1iv(this.addr,r),Zt(n,r));let a;this.type===i.SAMPLER_CUBE_SHADOW?a=pl(m0):a=_0;for(let o=0;o!==s;++o)t.setTextureCube(e[o]||a,r[o])}function z2(i,e,t){let n=this.cache,s=e.length,r=fl(t,s);$t(n,r)||(i.uniform1iv(this.addr,r),Zt(n,r));for(let a=0;a!==s;++a)t.setTexture2DArray(e[a]||g0,r[a])}function k2(i){switch(i){case 5126:return S2;case 35664:return b2;case 35665:return E2;case 35666:return T2;case 35674:return w2;case 35675:return A2;case 35676:return R2;case 5124:case 35670:return C2;case 35667:case 35671:return P2;case 35668:case 35672:return I2;case 35669:case 35673:return L2;case 5125:return N2;case 36294:return D2;case 36295:return U2;case 36296:return O2;case 35678:case 36198:case 36298:case 36306:case 35682:return F2;case 35679:case 36299:case 36307:return B2;case 35680:case 36300:case 36308:case 36293:return H2;case 36289:case 36303:case 36311:case 36292:return z2}}var Yc=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.setValue=M2(t.type)}},qc=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=k2(t.type)}},$c=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,n){let s=this.seq;for(let r=0,a=s.length;r!==a;++r){let o=s[r];o.setValue(e,t[o.id],n)}}},Vc=/(\w+)(\])?(\[|\.)?/g;function Ju(i,e){i.seq.push(e),i.map[e.id]=e}function G2(i,e,t){let n=i.name,s=n.length;for(Vc.lastIndex=0;;){let r=Vc.exec(n),a=Vc.lastIndex,o=r[1],l=r[2]==="]",c=r[3];if(l&&(o=o|0),c===void 0||c==="["&&a+2===s){Ju(t,c===void 0?new Yc(o,i,e):new qc(o,i,e));break}else{let d=t.map[o];d===void 0&&(d=new $c(o),Ju(t,d)),t=d}}}var Ts=class{constructor(e,t){this.seq=[],this.map={};let n=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let a=0;a<n;++a){let o=e.getActiveUniform(t,a),l=e.getUniformLocation(t,o.name);G2(o,l,this)}let s=[],r=[];for(let a of this.seq)a.type===e.SAMPLER_2D_SHADOW||a.type===e.SAMPLER_CUBE_SHADOW||a.type===e.SAMPLER_2D_ARRAY_SHADOW?s.push(a):r.push(a);s.length>0&&(this.seq=s.concat(r))}setValue(e,t,n,s){let r=this.map[t];r!==void 0&&r.setValue(e,n,s)}setOptional(e,t,n){let s=t[n];s!==void 0&&this.setValue(e,n,s)}static upload(e,t,n,s){for(let r=0,a=t.length;r!==a;++r){let o=t[r],l=n[o.id];l.needsUpdate!==!1&&o.setValue(e,l.value,s)}}static seqWithValue(e,t){let n=[];for(let s=0,r=e.length;s!==r;++s){let a=e[s];a.id in t&&n.push(a)}return n}};function Qu(i,e,t){let n=i.createShader(e);return i.shaderSource(n,t),i.compileShader(n),n}var V2=37297,W2=0;function X2(i,e){let t=i.split(`
`),n=[],s=Math.max(e-6,0),r=Math.min(e+6,t.length);for(let a=s;a<r;a++){let o=a+1;n.push(`${o===e?">":" "} ${o}: ${t[a]}`)}return n.join(`
`)}var ju=new rt;function Y2(i){_t._getMatrix(ju,_t.workingColorSpace,i);let e=`mat3( ${ju.elements.map(t=>t.toFixed(4))} )`;switch(_t.getTransfer(i)){case Js:return[e,"LinearTransferOETF"];case wt:return[e,"sRGBTransferOETF"];default:return Je("WebGLProgram: Unsupported color space: ",i),[e,"LinearTransferOETF"]}}function e0(i,e,t){let n=i.getShaderParameter(e,i.COMPILE_STATUS),r=(i.getShaderInfoLog(e)||"").trim();if(n&&r==="")return"";let a=/ERROR: 0:(\d+)/.exec(r);if(a){let o=parseInt(a[1]);return t.toUpperCase()+`

`+r+`

`+X2(i.getShaderSource(e),o)}else return r}function q2(i,e){let t=Y2(e);return[`vec4 ${i}( vec4 value ) {`,`	return ${t[1]}( vec4( ${t[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var $2={[Ir]:"Linear",[Lr]:"Reinhard",[Nr]:"Cineon",[Gi]:"ACESFilmic",[Ur]:"AgX",[Or]:"Neutral",[Dr]:"Custom"};function Z2(i,e){let t=$2[e];return t===void 0?(Je("WebGLProgram: Unsupported toneMapping:",e),"vec3 "+i+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+i+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}var cl=new O;function K2(){_t.getLuminanceCoefficients(cl);let i=cl.x.toFixed(4),e=cl.y.toFixed(4),t=cl.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${e}, ${t} );`,"	return dot( weights, rgb );","}"].join(`
`)}function J2(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(Xr).join(`
`)}function Q2(i){let e=[];for(let t in i){let n=i[t];n!==!1&&e.push("#define "+t+" "+n)}return e.join(`
`)}function j2(i,e){let t={},n=i.getProgramParameter(e,i.ACTIVE_ATTRIBUTES);for(let s=0;s<n;s++){let r=i.getActiveAttrib(e,s),a=r.name,o=1;r.type===i.FLOAT_MAT2&&(o=2),r.type===i.FLOAT_MAT3&&(o=3),r.type===i.FLOAT_MAT4&&(o=4),t[a]={type:r.type,location:i.getAttribLocation(e,a),locationSize:o}}return t}function Xr(i){return i!==""}function t0(i,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return i.replace(/NUM_SUN_LIGHTS/g,e.numSunLights).replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,e.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,e.numLightProbeGrids)}function n0(i,e){return i.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}var em=/^[ \t]*#include +<([\w\d./]+)>/gm;function Zc(i){return i.replace(em,tm)}function tm(i,e){let t=dt[e];if(t===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+e+">");return Zc(t)}var nm=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function i0(i){return i.replace(nm,im)}function im(i,e,t,n){let s="";for(let r=parseInt(e);r<parseInt(t);r++)s+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return s}function s0(i){let e=`precision ${i.precision} float;
	precision ${i.precision} int;
	precision ${i.precision} sampler2D;
	precision ${i.precision} samplerCube;
	precision ${i.precision} sampler3D;
	precision ${i.precision} sampler2DArray;
	precision ${i.precision} sampler2DShadow;
	precision ${i.precision} samplerCubeShadow;
	precision ${i.precision} sampler2DArrayShadow;
	precision ${i.precision} isampler2D;
	precision ${i.precision} isampler3D;
	precision ${i.precision} isamplerCube;
	precision ${i.precision} isampler2DArray;
	precision ${i.precision} usampler2D;
	precision ${i.precision} usampler3D;
	precision ${i.precision} usamplerCube;
	precision ${i.precision} usampler2DArray;
	`;return i.precision==="highp"?e+=`
#define HIGH_PRECISION`:i.precision==="mediump"?e+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(e+=`
#define LOW_PRECISION`),e}var sm={[Pr]:"SHADOWMAP_TYPE_PCF",[Ss]:"SHADOWMAP_TYPE_VSM"};function rm(i){return sm[i.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var am={[Mi]:"ENVMAP_MODE_REFRACTION"};function om(i){return i.envMap===!1?"ENVMAP_MODE_REFLECTION":am[i.envMapMode]||"ENVMAP_MODE_REFLECTION"}var lm={[Sc]:"ENVMAP_BLENDING_MULTIPLY",[yu]:"ENVMAP_BLENDING_MIX",[vu]:"ENVMAP_BLENDING_ADD"};function cm(i){return i.envMap===!1?"ENVMAP_BLENDING_NONE":lm[i.combine]||"ENVMAP_BLENDING_NONE"}function hm(i,e,t,n){let s=i.getContext(),r=t.defines,a=t.vertexShader,o=t.fragmentShader,l=rm(t),c=t.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",h=om(t),d=cm(t),u=J2(t),f=Q2(r),m=s.createProgram(),_,p,g=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(_=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f].filter(Xr).join(`
`),_.length>0&&(_+=`
`),p=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f].filter(Xr).join(`
`),p.length>0&&(p+=`
`)):(_=[s0(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.batchingColor?"#define USE_BATCHING_COLOR":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.instancingMorph?"#define USE_INSTANCING_MORPH":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+h:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+t.diffuseRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexNormals?"#define HAS_NORMAL":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+l:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(Xr).join(`
`),p=[s0(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+c:"",t.envMap?"#define "+h:"",t.envMap?"#define "+d:"",t.envMapPMREM?"#define ENVMAP_MAX_LOD "+t.envMapMaxLod+".0":"",t.envMapPMREM?"#define ENVMAP_SIZE "+t.envMapSize+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.dispersion?"#define USE_DISPERSION":"",t.retroreflection?"#define USE_RETROREFLECTION":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas||t.batchingColor?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+l:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==Yn?"#define TONE_MAPPING":"",t.toneMapping!==Yn?dt.tonemapping_pars_fragment:"",t.toneMapping!==Yn?Z2("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",dt.colorspace_pars_fragment,q2("linearToOutputTexel",t.outputColorSpace),K2(),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(Xr).join(`
`)),a=Zc(a),a=t0(a,t),a=n0(a,t),o=Zc(o),o=t0(o,t),o=n0(o,t),a=i0(a),o=i0(o),t.isRawShaderMaterial!==!0&&(g=`#version 300 es
`,_=[u,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+_,p=["#define varying in",t.glslVersion===Uc?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===Uc?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+p);let y=g+_+a,S=g+p+o,v=Qu(s,s.VERTEX_SHADER,y),w=Qu(s,s.FRAGMENT_SHADER,S);s.attachShader(m,v),s.attachShader(m,w),t.index0AttributeName!==void 0?s.bindAttribLocation(m,0,t.index0AttributeName):t.hasPositionAttribute===!0&&s.bindAttribLocation(m,0,"position"),s.linkProgram(m);function T(R){if(i.debug.checkShaderErrors){let L=s.getProgramInfoLog(m)||"",D=s.getShaderInfoLog(v)||"",U=s.getShaderInfoLog(w)||"",B=L.trim(),V=D.trim(),J=U.trim(),G=!0,z=!0;if(s.getProgramParameter(m,s.LINK_STATUS)===!1)if(G=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(s,m,v,w);else{let q=e0(s,v,"vertex"),Q=e0(s,w,"fragment");et("WebGLProgram: Shader Error "+s.getError()+" - VALIDATE_STATUS "+s.getProgramParameter(m,s.VALIDATE_STATUS)+`

Material Name: `+R.name+`
Material Type: `+R.type+`

Program Info Log: `+B+`
`+q+`
`+Q)}else B!==""?Je("WebGLProgram: Program Info Log:",B):(V===""||J==="")&&(z=!1);z&&(R.diagnostics={runnable:G,programLog:B,vertexShader:{log:V,prefix:_},fragmentShader:{log:J,prefix:p}})}s.deleteShader(v),s.deleteShader(w),x=new Ts(s,m),E=j2(s,m)}let x;this.getUniforms=function(){return x===void 0&&T(this),x};let E;this.getAttributes=function(){return E===void 0&&T(this),E};let I=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return I===!1&&(I=s.getProgramParameter(m,V2)),I},this.destroy=function(){n.releaseStatesOfProgram(this),s.deleteProgram(m),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=W2++,this.cacheKey=e,this.usedTimes=1,this.program=m,this.vertexShader=v,this.fragmentShader=w,this}var um=0,Kc=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e,t,n){let s=this._getShaderCacheForMaterial(e);return s.has(t)===!1&&(s.add(t),t.usedTimes++),s.has(n)===!1&&(s.add(n),n.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let n of t)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(e),this}getVertexShaderStage(e){return this._getShaderStage(e.vertexShader)}getFragmentShaderStage(e){return this._getShaderStage(e.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,n=t.get(e);return n===void 0&&(n=new Set,t.set(e,n)),n}_getShaderStage(e){let t=this.shaderCache,n=t.get(e);return n===void 0&&(n=new Jc(e),t.set(e,n)),n}},Jc=class{constructor(e){this.id=um++,this.code=e,this.usedTimes=0}};function dm(i){return i===Si||i===Gr||i===Vr}function fm(i,e,t,n,s,r){let a=new er,o=new Kc,l=new Set,c=[],h=new Map,d=n.logarithmicDepthBuffer,u={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function f(x){return l.add(x),x===0?"uv":`uv${x}`}function m(x,E,I,R,L,D){let U=R.fog,B=L.geometry,V=x.isMeshStandardMaterial||x.isMeshLambertMaterial||x.isMeshPhongMaterial?R.environment:null,J=x.isMeshStandardMaterial||x.isMeshLambertMaterial&&!x.envMap||x.isMeshPhongMaterial&&!x.envMap,G=e.get(x.envMap||V,J),z=u[x.type],q=n.precision;x.precision!==null&&(q=n.getMaxPrecision(x.precision),q!==x.precision&&Je("WebGLProgram.getParameters:",x.precision,"not supported, using",q,"instead."));let Q=B.morphAttributes.position||B.morphAttributes.normal||B.morphAttributes.color,k=Q!==void 0?Q.length:0,he=0;B.morphAttributes.position!==void 0&&(he=1),B.morphAttributes.normal!==void 0&&(he=2),B.morphAttributes.color!==void 0&&(he=3);let W,H,ne,de;if(z){let Ie=Zn[z];W=Ie.vertexShader,H=Ie.fragmentShader}else{W=x.vertexShader,H=x.fragmentShader;let Ie=o.getVertexShaderStage(x),it=o.getFragmentShaderStage(x);o.update(x,Ie,it),ne=Ie.id,de=it.id}let ce=i.getRenderTarget(),se=i.state.buffers.depth.getReversed(),Se=L.isInstancedMesh===!0,qe=L.isBatchedMesh===!0,_e=!!x.map,Ve=!!x.matcap,Ye=!!G,ge=Ye&&G.isPMREMTexture===!0,ze=!!x.aoMap,Xe=!!x.lightMap,Qe=!!x.bumpMap&&x.wireframe===!1,Ze=!!x.normalMap,ht=!!x.displacementMap,pt=!!x.emissiveMap,vt=!!x.metalnessMap,gt=!!x.roughnessMap,lt=x.anisotropy>0,C=x.clearcoat>0,De=x.diffuseRoughness>0,Te=x.dispersion>0,we=x.retroreflectivity>0,le=x.iridescence>0,at=x.sheen>0,Ue=x.transmission>0,He=lt&&!!x.anisotropyMap,A=C&&!!x.clearcoatMap,M=C&&!!x.clearcoatNormalMap,X=C&&!!x.clearcoatRoughnessMap,ue=De&&!!x.diffuseRoughnessMap,ae=le&&!!x.iridescenceMap,oe=le&&!!x.iridescenceThicknessMap,ve=at&&!!x.sheenColorMap,ee=at&&!!x.sheenRoughnessMap,te=!!x.specularMap,Me=!!x.specularColorMap,Oe=!!x.specularIntensityMap,N=Ue&&!!x.transmissionMap,Z=Ue&&!!x.thicknessMap,fe=!!x.gradientMap,ye=!!x.alphaMap,Re=x.alphaTest>0,Pe=!!x.alphaHash,We=!!x.extensions,pe=Yn;x.toneMapped&&(ce===null||ce.isXRRenderTarget===!0)&&(pe=i.toneMapping);let nt=ge?G.isCompressedCubeTexture?G.image[0].mipmaps:G.mipmaps:null,Be={shaderID:z,shaderType:x.type,shaderName:x.name,vertexShader:W,fragmentShader:H,defines:x.defines,customVertexShaderID:ne,customFragmentShaderID:de,isRawShaderMaterial:x.isRawShaderMaterial===!0,glslVersion:x.glslVersion,precision:q,batching:qe,batchingColor:qe&&L._colorsTexture!==null,instancing:Se,instancingColor:Se&&L.instanceColor!==null,instancingMorph:Se&&L.morphTexture!==null,outputColorSpace:ce===null?i.outputColorSpace:ce.isXRRenderTarget===!0?ce.texture.colorSpace:_t.workingColorSpace,alphaToCoverage:!!x.alphaToCoverage,map:_e,matcap:Ve,envMap:Ye,envMapMode:Ye&&G.mapping,envMapPMREM:ge,envMapMaxLod:ge?nt.length-1:null,envMapSize:ge?nt[0].width:null,aoMap:ze,lightMap:Xe,bumpMap:Qe,normalMap:Ze,displacementMap:ht,emissiveMap:pt,normalMapObjectSpace:Ze&&x.normalMapType===bu,normalMapTangentSpace:Ze&&x.normalMapType===al,packedNormalMap:Ze&&x.normalMapType===al&&dm(x.normalMap.format),metalnessMap:vt,roughnessMap:gt,anisotropy:lt,anisotropyMap:He,clearcoat:C,clearcoatMap:A,clearcoatNormalMap:M,clearcoatRoughnessMap:X,diffuseRoughness:De,diffuseRoughnessMap:ue,dispersion:Te,retroreflection:we,iridescence:le,iridescenceMap:ae,iridescenceThicknessMap:oe,sheen:at,sheenColorMap:ve,sheenRoughnessMap:ee,specularMap:te,specularColorMap:Me,specularIntensityMap:Oe,transmission:Ue,transmissionMap:N,thicknessMap:Z,gradientMap:fe,opaque:x.transparent===!1&&x.blending===vi&&x.alphaToCoverage===!1,alphaMap:ye,alphaTest:Re,alphaHash:Pe,combine:x.combine,mapUv:_e&&f(x.map.channel),aoMapUv:ze&&f(x.aoMap.channel),lightMapUv:Xe&&f(x.lightMap.channel),bumpMapUv:Qe&&f(x.bumpMap.channel),normalMapUv:Ze&&f(x.normalMap.channel),displacementMapUv:ht&&f(x.displacementMap.channel),emissiveMapUv:pt&&f(x.emissiveMap.channel),metalnessMapUv:vt&&f(x.metalnessMap.channel),roughnessMapUv:gt&&f(x.roughnessMap.channel),anisotropyMapUv:He&&f(x.anisotropyMap.channel),clearcoatMapUv:A&&f(x.clearcoatMap.channel),clearcoatNormalMapUv:M&&f(x.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:X&&f(x.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:ue&&f(x.diffuseRoughnessMap.channel),iridescenceMapUv:ae&&f(x.iridescenceMap.channel),iridescenceThicknessMapUv:oe&&f(x.iridescenceThicknessMap.channel),sheenColorMapUv:ve&&f(x.sheenColorMap.channel),sheenRoughnessMapUv:ee&&f(x.sheenRoughnessMap.channel),specularMapUv:te&&f(x.specularMap.channel),specularColorMapUv:Me&&f(x.specularColorMap.channel),specularIntensityMapUv:Oe&&f(x.specularIntensityMap.channel),transmissionMapUv:N&&f(x.transmissionMap.channel),thicknessMapUv:Z&&f(x.thicknessMap.channel),alphaMapUv:ye&&f(x.alphaMap.channel),vertexTangents:!!B.attributes.tangent&&(Ze||lt),vertexNormals:!!B.attributes.normal,vertexColors:x.vertexColors,vertexAlphas:x.vertexColors===!0&&!!B.attributes.color&&B.attributes.color.itemSize===4,pointsUvs:L.isPoints===!0&&!!B.attributes.uv&&(_e||ye),fog:!!U,useFog:x.fog===!0,fogExp2:!!U&&U.isFogExp2,flatShading:x.wireframe===!1&&(x.flatShading===!0||B.attributes.normal===void 0&&Ze===!1&&(x.isMeshLambertMaterial||x.isMeshPhongMaterial||x.isMeshStandardMaterial||x.isMeshPhysicalMaterial)),sizeAttenuation:x.sizeAttenuation===!0,logarithmicDepthBuffer:d,reversedDepthBuffer:se,skinning:L.isSkinnedMesh===!0,hasPositionAttribute:B.attributes.position!==void 0,morphTargets:B.morphAttributes.position!==void 0,morphNormals:B.morphAttributes.normal!==void 0,morphColors:B.morphAttributes.color!==void 0,morphTargetsCount:k,morphTextureStride:he,numSunLights:E.sun.length,numDirLights:E.directional.length,numPointLights:E.point.length,numSpotLights:E.spot.length,numSpotLightMaps:E.spotLightMap.length,numRectAreaLights:E.rectArea.length,numHemiLights:E.hemi.length,numSunLightShadows:E.sunShadowMap.length,numDirLightShadows:E.directionalShadowMap.length,numPointLightShadows:E.pointShadowMap.length,numSpotLightShadows:E.spotShadowMap.length,numSpotLightShadowsWithMaps:E.numSpotLightShadowsWithMaps,numLightProbeGrids:D.filter(Ie=>Ie.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:x.dithering,shadowMapEnabled:i.shadowMap.enabled&&I.length>0,shadowMapType:i.shadowMap.type,toneMapping:pe,decodeVideoTexture:_e&&x.map.isVideoTexture===!0&&_t.getTransfer(x.map.colorSpace)===wt,decodeVideoTextureEmissive:pt&&x.emissiveMap.isVideoTexture===!0&&_t.getTransfer(x.emissiveMap.colorSpace)===wt,premultipliedAlpha:x.premultipliedAlpha,doubleSided:x.side===ln,flipSided:x.side===jt,useDepthPacking:x.depthPacking>=0,depthPacking:x.depthPacking||0,index0AttributeName:x.index0AttributeName,extensionClipCullDistance:We&&x.extensions.clipCullDistance===!0&&t.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(We&&x.extensions.multiDraw===!0||qe)&&t.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:t.has("KHR_parallel_shader_compile"),customProgramCacheKey:x.customProgramCacheKey()};return Be.vertexUv1s=l.has(1),Be.vertexUv2s=l.has(2),Be.vertexUv3s=l.has(3),l.clear(),Be}function _(x){let E=[];if(x.shaderID?E.push(x.shaderID):(E.push(x.customVertexShaderID),E.push(x.customFragmentShaderID)),x.defines!==void 0)for(let I in x.defines)E.push(I),E.push(x.defines[I]);return x.isRawShaderMaterial===!1&&(p(E,x),g(E,x)),E.push(x.customProgramCacheKey),E.join()}function p(x,E){x.push(E.precision),x.push(E.outputColorSpace),x.push(E.envMapMode),x.push(E.envMapPMREM),x.push(E.envMapMaxLod),x.push(E.envMapSize),x.push(E.mapUv),x.push(E.alphaMapUv),x.push(E.lightMapUv),x.push(E.aoMapUv),x.push(E.bumpMapUv),x.push(E.normalMapUv),x.push(E.displacementMapUv),x.push(E.emissiveMapUv),x.push(E.metalnessMapUv),x.push(E.roughnessMapUv),x.push(E.anisotropyMapUv),x.push(E.clearcoatMapUv),x.push(E.clearcoatNormalMapUv),x.push(E.clearcoatRoughnessMapUv),x.push(E.diffuseRoughnessMapUv),x.push(E.iridescenceMapUv),x.push(E.iridescenceThicknessMapUv),x.push(E.sheenColorMapUv),x.push(E.sheenRoughnessMapUv),x.push(E.specularMapUv),x.push(E.specularColorMapUv),x.push(E.specularIntensityMapUv),x.push(E.transmissionMapUv),x.push(E.thicknessMapUv),x.push(E.combine),x.push(E.fogExp2),x.push(E.sizeAttenuation),x.push(E.morphTargetsCount),x.push(E.numSunLights),x.push(E.numDirLights),x.push(E.numPointLights),x.push(E.numSpotLights),x.push(E.numSpotLightMaps),x.push(E.numHemiLights),x.push(E.numRectAreaLights),x.push(E.numSunLightShadows),x.push(E.numDirLightShadows),x.push(E.numPointLightShadows),x.push(E.numSpotLightShadows),x.push(E.numSpotLightShadowsWithMaps),x.push(E.numLightProbeGrids),x.push(E.shadowMapType),x.push(E.toneMapping),x.push(E.numClippingPlanes),x.push(E.numClipIntersection),x.push(E.depthPacking)}function g(x,E){a.disableAll(),E.instancing&&a.enable(0),E.instancingColor&&a.enable(1),E.instancingMorph&&a.enable(2),E.matcap&&a.enable(3),E.envMap&&a.enable(4),E.normalMapObjectSpace&&a.enable(5),E.normalMapTangentSpace&&a.enable(6),E.clearcoat&&a.enable(7),E.iridescence&&a.enable(8),E.alphaTest&&a.enable(9),E.vertexColors&&a.enable(10),E.vertexAlphas&&a.enable(11),E.vertexUv1s&&a.enable(12),E.vertexUv2s&&a.enable(13),E.vertexUv3s&&a.enable(14),E.vertexTangents&&a.enable(15),E.anisotropy&&a.enable(16),E.alphaHash&&a.enable(17),E.batching&&a.enable(18),E.dispersion&&a.enable(19),E.retroreflection&&a.enable(24),E.diffuseRoughness&&a.enable(25),E.batchingColor&&a.enable(20),E.gradientMap&&a.enable(21),E.packedNormalMap&&a.enable(22),E.vertexNormals&&a.enable(23),x.push(a.mask),a.disableAll(),E.fog&&a.enable(0),E.useFog&&a.enable(1),E.flatShading&&a.enable(2),E.logarithmicDepthBuffer&&a.enable(3),E.reversedDepthBuffer&&a.enable(4),E.skinning&&a.enable(5),E.morphTargets&&a.enable(6),E.morphNormals&&a.enable(7),E.morphColors&&a.enable(8),E.premultipliedAlpha&&a.enable(9),E.shadowMapEnabled&&a.enable(10),E.doubleSided&&a.enable(11),E.flipSided&&a.enable(12),E.useDepthPacking&&a.enable(13),E.dithering&&a.enable(14),E.transmission&&a.enable(15),E.sheen&&a.enable(16),E.opaque&&a.enable(17),E.pointsUvs&&a.enable(18),E.decodeVideoTexture&&a.enable(19),E.decodeVideoTextureEmissive&&a.enable(20),E.alphaToCoverage&&a.enable(21),E.numLightProbeGrids>0&&a.enable(22),E.hasPositionAttribute&&a.enable(23),x.push(a.mask)}function y(x){let E=u[x.type],I;if(E){let R=Zn[E];I=li.clone(R.uniforms)}else I=x.uniforms;return I}function S(x,E){let I=h.get(E);return I!==void 0?++I.usedTimes:(I=new hm(i,E,x,s),c.push(I),h.set(E,I)),I}function v(x){if(--x.usedTimes===0){let E=c.indexOf(x);c[E]=c[c.length-1],c.pop(),h.delete(x.cacheKey),x.destroy()}}function w(x){o.remove(x)}function T(){o.dispose()}return{getParameters:m,getProgramCacheKey:_,getUniforms:y,acquireProgram:S,releaseProgram:v,releaseShaderCache:w,programs:c,dispose:T}}function pm(){let i=new WeakMap;function e(a){return i.has(a)}function t(a){let o=i.get(a);return o===void 0&&(o={},i.set(a,o)),o}function n(a){i.delete(a)}function s(a,o,l){i.get(a)[o]=l}function r(){i=new WeakMap}return{has:e,get:t,remove:n,update:s,dispose:r}}function mm(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.material.id!==e.material.id?i.material.id-e.material.id:i.materialVariant!==e.materialVariant?i.materialVariant-e.materialVariant:i.z!==e.z?i.z-e.z:i.id-e.id}function r0(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.z!==e.z?e.z-i.z:i.id-e.id}function a0(){let i=[],e=0,t=[],n=[],s=[];function r(){e=0,t.length=0,n.length=0,s.length=0}function a(u){let f=0;return u.isInstancedMesh&&(f+=2),u.isSkinnedMesh&&(f+=1),f}function o(u,f,m,_,p,g){let y=i[e];return y===void 0?(y={id:u.id,object:u,geometry:f,material:m,materialVariant:a(u),groupOrder:_,renderOrder:u.renderOrder,z:p,group:g},i[e]=y):(y.id=u.id,y.object=u,y.geometry=f,y.material=m,y.materialVariant=a(u),y.groupOrder=_,y.renderOrder=u.renderOrder,y.z=p,y.group=g),e++,y}function l(u,f,m,_,p,g,y){y.reversedDepth===!0&&(p=-p);let S=o(u,f,m,_,p,g);m.transmission>0?n.push(S):m.transparent===!0?s.push(S):t.push(S)}function c(u,f,m,_,p,g){let y=o(u,f,m,_,p,g);m.transmission>0?n.unshift(y):m.transparent===!0?s.unshift(y):t.unshift(y)}function h(u,f){t.length>1&&t.sort(u||mm),n.length>1&&n.sort(f||r0),s.length>1&&s.sort(f||r0)}function d(){for(let u=e,f=i.length;u<f;u++){let m=i[u];if(m.id===null)break;m.id=null,m.object=null,m.geometry=null,m.material=null,m.group=null}}return{opaque:t,transmissive:n,transparent:s,init:r,push:l,unshift:c,finish:d,sort:h}}function gm(){let i=new WeakMap;function e(n,s){let r=i.get(n),a;return r===void 0?(a=new a0,i.set(n,[a])):s>=r.length?(a=new a0,r.push(a)):a=r[s],a}function t(){i=new WeakMap}return{get:e,dispose:t}}function xm(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={direction:new O,color:new ie};break;case"SpotLight":t={position:new O,direction:new O,color:new ie,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new O,color:new ie,distance:0,decay:0};break;case"HemisphereLight":t={direction:new O,skyColor:new ie,groundColor:new ie};break;case"RectAreaLight":t={color:new ie,position:new O,halfWidth:new O,halfHeight:new O};break}return i[e.id]=t,t}}}function _m(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Ee};break;case"SpotLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Ee};break;case"PointLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Ee,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[e.id]=t,t}}}var ym=0;function vm(i,e){return(e.castShadow?2:0)-(i.castShadow?2:0)+(e.map?1:0)-(i.map?1:0)}function Mm(i){let e=new xm,t=_m(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},s=new O,r=new At,a=new At;function o(c){let h=0,d=0,u=0,f=0,m=0,_=0,p=0,g=0,y=0,S=0,v=0,w=0,T=0,x=0,E=0,I=0;c.sort(vm);for(let L=0,D=c.length;L<D;L++){let U=c[L],B=U.color,V=U.intensity,J=U.distance,G=null;if(U.shadow&&U.shadow.map&&(U.shadow.map.texture.format===Si?G=U.shadow.map.texture:G=U.shadow.map.depthTexture||U.shadow.map.texture),U.isAmbientLight)h+=B.r*V,d+=B.g*V,u+=B.b*V;else if(U.isSunLight){let z=e.get(U);if(z.color.copy(U.color).multiplyScalar(U.intensity),U.castShadow){let q=U.shadow,Q=t.get(U);Q.shadowIntensity=q.intensity,Q.shadowBias=q.bias,Q.shadowNormalBias=q.normalBias,Q.shadowRadius=q.radius,Q.shadowMapSize.copy(q.mapSize).multiply(q.getFrameExtents()),n.sunShadow[m]=Q,n.sunShadowMap[m]=G;let k=q.getViewportCount();for(let he=0;he<k;he++)n.sunShadowMatrix[_+he]=q.getMatrix(he),n.sunShadowCascade[_+he]=q._cascadeData[he];_+=k,m++}n.sun[f]=z,f++}else if(U.isDirectionalLight){let z=e.get(U);if(z.color.copy(U.color).multiplyScalar(U.intensity),U.castShadow){let q=U.shadow,Q=t.get(U);Q.shadowIntensity=q.intensity,Q.shadowBias=q.bias,Q.shadowNormalBias=q.normalBias,Q.shadowRadius=q.radius,Q.shadowMapSize=q.mapSize,n.directionalShadow[p]=Q,n.directionalShadowMap[p]=G,n.directionalShadowMatrix[p]=U.shadow.matrix,w++}n.directional[p]=z,p++}else if(U.isSpotLight){let z=e.get(U);z.position.setFromMatrixPosition(U.matrixWorld),z.color.copy(B).multiplyScalar(V),z.distance=J,z.coneCos=Math.cos(U.angle),z.penumbraCos=Math.cos(U.angle*(1-U.penumbra)),z.decay=U.decay,n.spot[y]=z;let q=U.shadow;if(U.map&&(n.spotLightMap[E]=U.map,E++,q.updateMatrices(U),U.castShadow&&I++),n.spotLightMatrix[y]=q.matrix,U.castShadow){let Q=t.get(U);Q.shadowIntensity=q.intensity,Q.shadowBias=q.bias,Q.shadowNormalBias=q.normalBias,Q.shadowRadius=q.radius,Q.shadowMapSize=q.mapSize,n.spotShadow[y]=Q,n.spotShadowMap[y]=G,x++}y++}else if(U.isRectAreaLight){let z=e.get(U);z.color.copy(B).multiplyScalar(V),z.halfWidth.set(U.width*.5,0,0),z.halfHeight.set(0,U.height*.5,0),n.rectArea[S]=z,S++}else if(U.isPointLight){let z=e.get(U);if(z.color.copy(U.color).multiplyScalar(U.intensity),z.distance=U.distance,z.decay=U.decay,U.castShadow){let q=U.shadow,Q=t.get(U);Q.shadowIntensity=q.intensity,Q.shadowBias=q.bias,Q.shadowNormalBias=q.normalBias,Q.shadowRadius=q.radius,Q.shadowMapSize=q.mapSize,Q.shadowCameraNear=q.camera.near,Q.shadowCameraFar=q.camera.far,n.pointShadow[g]=Q,n.pointShadowMap[g]=G,n.pointShadowMatrix[g]=U.shadow.matrix,T++}n.point[g]=z,g++}else if(U.isHemisphereLight){let z=e.get(U);z.skyColor.copy(U.color).multiplyScalar(V),z.groundColor.copy(U.groundColor).multiplyScalar(V),n.hemi[v]=z,v++}}S>0&&(i.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=Ne.LTC_FLOAT_1,n.rectAreaLTC2=Ne.LTC_FLOAT_2):(n.rectAreaLTC1=Ne.LTC_HALF_1,n.rectAreaLTC2=Ne.LTC_HALF_2)),n.ambient[0]=h,n.ambient[1]=d,n.ambient[2]=u;let R=n.hash;(R.sunLength!==f||R.directionalLength!==p||R.pointLength!==g||R.spotLength!==y||R.rectAreaLength!==S||R.hemiLength!==v||R.numSunShadows!==m||R.numDirectionalShadows!==w||R.numPointShadows!==T||R.numSpotShadows!==x||R.numSpotMaps!==E)&&(n.sun.length=f,n.directional.length=p,n.spot.length=y,n.rectArea.length=S,n.point.length=g,n.hemi.length=v,n.sunShadow.length=m,n.sunShadowMap.length=m,n.sunShadowMatrix.length=_,n.sunShadowCascade.length=_,n.directionalShadow.length=w,n.directionalShadowMap.length=w,n.directionalShadowMatrix.length=w,n.pointShadow.length=T,n.pointShadowMap.length=T,n.pointShadowMatrix.length=T,n.spotShadow.length=x,n.spotShadowMap.length=x,n.spotLightMatrix.length=x+E-I,n.spotLightMap.length=E,n.numSpotLightShadowsWithMaps=I,R.sunLength=f,R.directionalLength=p,R.pointLength=g,R.spotLength=y,R.rectAreaLength=S,R.hemiLength=v,R.numSunShadows=m,R.numDirectionalShadows=w,R.numPointShadows=T,R.numSpotShadows=x,R.numSpotMaps=E,n.version=ym++)}function l(c,h){let d=0,u=0,f=0,m=0,_=0,p=0,g=h.matrixWorldInverse;for(let y=0,S=c.length;y<S;y++){let v=c[y];if(v.isSunLight){let w=n.sun[d];w.direction.setFromMatrixPosition(v.matrixWorld),w.direction.transformDirection(g),d++}else if(v.isDirectionalLight){let w=n.directional[u];w.direction.setFromMatrixPosition(v.matrixWorld),s.setFromMatrixPosition(v.target.matrixWorld),w.direction.sub(s),w.direction.transformDirection(g),u++}else if(v.isSpotLight){let w=n.spot[m];w.position.setFromMatrixPosition(v.matrixWorld),w.position.applyMatrix4(g),w.direction.setFromMatrixPosition(v.matrixWorld),s.setFromMatrixPosition(v.target.matrixWorld),w.direction.sub(s),w.direction.transformDirection(g),m++}else if(v.isRectAreaLight){let w=n.rectArea[_];w.position.setFromMatrixPosition(v.matrixWorld),w.position.applyMatrix4(g),a.identity(),r.copy(v.matrixWorld),r.premultiply(g),a.extractRotation(r),w.halfWidth.set(v.width*.5,0,0),w.halfHeight.set(0,v.height*.5,0),w.halfWidth.applyMatrix4(a),w.halfHeight.applyMatrix4(a),_++}else if(v.isPointLight){let w=n.point[f];w.position.setFromMatrixPosition(v.matrixWorld),w.position.applyMatrix4(g),f++}else if(v.isHemisphereLight){let w=n.hemi[p];w.direction.setFromMatrixPosition(v.matrixWorld),w.direction.transformDirection(g),p++}}}return{setup:o,setupView:l,state:n}}function o0(i){let e=new Mm(i),t=[],n=[],s=[];function r(d){h.camera=d,t.length=0,n.length=0,s.length=0}function a(d){d.isLightProbeGrid?s.push(d):t.push(d)}function o(d){n.push(d)}function l(){e.setup(t),s.sort((d,u)=>d.priority-u.priority||d.id-u.id)}function c(d){e.setupView(t,d)}let h={lightsArray:t,shadowsArray:n,lightProbeGridArray:s,camera:null,lights:e,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:h,setupLights:l,setupLightsView:c,pushLight:a,pushShadow:o}}function Sm(i){let e=new WeakMap;function t(s,r=0){let a=e.get(s),o;return a===void 0?(o=new o0(i),e.set(s,[o])):r>=a.length?(o=new o0(i),a.push(o)):o=a[r],o}function n(){e=new WeakMap}return{get:t,dispose:n}}var bm=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,Em=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution, 0.0 ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution, 0.0 ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,Tm=[new O(1,0,0),new O(-1,0,0),new O(0,1,0),new O(0,-1,0),new O(0,0,1),new O(0,0,-1)],wm=[new O(0,-1,0),new O(0,-1,0),new O(0,0,1),new O(0,0,-1),new O(0,-1,0),new O(0,-1,0)],l0=new At,Wr=new O,Wc=new O;function Am(i,e,t){let n=new mi,s=new Ee,r=new Ee,a=new Dt,o=new oo,l=new lo,c={},h=t.maxTextureSize,d={[yi]:jt,[jt]:yi,[ln]:ln},u=new Bt({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new Ee},radius:{value:4}},vertexShader:bm,fragmentShader:Em}),f=u.clone();f.defines.HORIZONTAL_PASS=1;let m=new bt;m.setAttribute("position",new ot(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let _=new be(m,u),p=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Pr;let g=this.type;this.render=function(T,x,E){if(p.enabled===!1||p.autoUpdate===!1&&p.needsUpdate===!1||T.length===0)return;this.type===Mo&&(Je("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=Pr);let I=i.getRenderTarget(),R=i.getActiveCubeFace(),L=i.getActiveMipmapLevel(),D=i.state;D.setBlending(si),D.buffers.depth.getReversed()===!0?D.buffers.color.setClear(0,0,0,0):D.buffers.color.setClear(1,1,1,1),D.buffers.depth.setTest(!0),D.setScissorTest(!1);let U=g!==this.type;U&&x.traverse(function(B){B.material&&(Array.isArray(B.material)?B.material.forEach(V=>V.needsUpdate=!0):B.material.needsUpdate=!0)});for(let B=0,V=T.length;B<V;B++){let J=T[B],G=J.shadow;if(G===void 0){Je("WebGLShadowMap:",J,"has no shadow.");continue}if(G.autoUpdate===!1&&G.needsUpdate===!1)continue;s.copy(G.mapSize);let z=G.getFrameExtents();s.multiply(z),r.copy(G.mapSize),(s.x>h||s.y>h)&&(s.x>h&&(r.x=Math.floor(h/z.x),s.x=r.x*z.x,G.mapSize.x=r.x),s.y>h&&(r.y=Math.floor(h/z.y),s.y=r.y*z.y,G.mapSize.y=r.y));let q=i.state.buffers.depth.getReversed();if(G.camera._reversedDepth=q,G.map===null||U===!0){if(G.map!==null&&(G.map.depthTexture!==null&&(G.map.depthTexture.dispose(),G.map.depthTexture=null),G.map.dispose()),this.type===Ss){if(J.isPointLight){Je("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}G.map=new Gt(s.x,s.y,{format:Si,type:qt,minFilter:Qt,magFilter:Qt,generateMipmaps:!1}),G.map.texture.name=J.name+".shadowMap",G.map.depthTexture=new ii(s.x,s.y,mn),G.map.depthTexture.name=J.name+".shadowMapDepth",G.map.depthTexture.format=Hn,G.map.depthTexture.compareFunction=null,G.map.depthTexture.minFilter=kt,G.map.depthTexture.magFilter=kt}else J.isPointLight?(G.map=new Yr(s.x),G.map.depthTexture=new hr(s.x,Cn)):(G.map=new Gt(s.x,s.y),G.map.depthTexture=new ii(s.x,s.y,Cn)),G.map.depthTexture.name=J.name+".shadowMap",G.map.depthTexture.format=Hn,this.type===Pr?(G.map.depthTexture.compareFunction=q?Lc:Ic,G.map.depthTexture.minFilter=Qt,G.map.depthTexture.magFilter=Qt):(G.map.depthTexture.compareFunction=null,G.map.depthTexture.minFilter=kt,G.map.depthTexture.magFilter=kt);G.camera.updateProjectionMatrix()}G.map.isWebGLCubeRenderTarget!==!0&&(G.map.width!==s.x||G.map.height!==s.y)&&G.map.setSize(s.x,s.y);let Q=G.map.isWebGLCubeRenderTarget?6:G.getViewportCount();J.isPointLight!==!0&&G.updateMatrices(J,E);let k=(G.camera.layers.mask&4294967294)!==0?G.camera.layers:E.layers;for(let he=0;he<Q;he++){let W=G.getCamera(he);if(J.isPointLight){let H=G.camera,ne=G.matrix,de=J.distance||H.far;de!==H.far&&(H.far=de,H.updateProjectionMatrix()),Wr.setFromMatrixPosition(J.matrixWorld),H.position.copy(Wr),Wc.copy(H.position),Wc.add(Tm[he]),H.up.copy(wm[he]),H.lookAt(Wc),H.updateMatrixWorld(),ne.makeTranslation(-Wr.x,-Wr.y,-Wr.z),l0.multiplyMatrices(H.projectionMatrix,H.matrixWorldInverse),G._frustum.setFromProjectionMatrix(l0,H.coordinateSystem,H.reversedDepth)}if(G.map.isWebGLCubeRenderTarget)i.setRenderTarget(G.map,he),i.clear();else{he===0&&(i.setRenderTarget(G.map),i.clear());let H=G.getViewport(he);a.set(r.x*H.x,r.y*H.y,r.x*H.z,r.y*H.w),D.viewport(a)}n=G.getFrustum(he),v(x,E,W,J,k,this.type)}G.isPointLightShadow!==!0&&this.type===Ss&&y(G,E),G.needsUpdate=!1}g=this.type,p.needsUpdate=!1,i.setRenderTarget(I,R,L)};function y(T,x){let E=e.update(_);u.defines.VSM_SAMPLES!==T.blurSamples&&(u.defines.VSM_SAMPLES=T.blurSamples,f.defines.VSM_SAMPLES=T.blurSamples,u.needsUpdate=!0,f.needsUpdate=!0),T.mapPass===null?T.mapPass=new Gt(s.x,s.y,{format:Si,type:qt}):(T.mapPass.width!==T.map.width||T.mapPass.height!==T.map.height)&&T.mapPass.setSize(T.map.width,T.map.height),u.uniforms.shadow_pass.value=T.map.depthTexture,u.uniforms.resolution.value.set(T.map.width,T.map.height),u.uniforms.radius.value=T.radius,i.setRenderTarget(T.mapPass),i.clear(),i.renderBufferDirect(x,null,E,u,_,null),f.uniforms.shadow_pass.value=T.mapPass.texture,f.uniforms.resolution.value.set(T.map.width,T.map.height),f.uniforms.radius.value=T.radius,i.setRenderTarget(T.map),i.clear(),i.renderBufferDirect(x,null,E,f,_,null)}function S(T,x,E,I){let R=null,L=E.isPointLight===!0?T.customDistanceMaterial:T.customDepthMaterial;if(L!==void 0)R=L;else if(R=E.isPointLight===!0?l:o,i.localClippingEnabled&&x.clipShadows===!0&&Array.isArray(x.clippingPlanes)&&x.clippingPlanes.length!==0||x.displacementMap&&x.displacementScale!==0||x.alphaMap&&x.alphaTest>0||x.map&&x.alphaTest>0||x.alphaToCoverage===!0){let D=R.uuid,U=x.uuid,B=c[D];B===void 0&&(B={},c[D]=B);let V=B[U];V===void 0&&(V=R.clone(),B[U]=V,x.addEventListener("dispose",w)),R=V}if(R.visible=x.visible,R.wireframe=x.wireframe,I===Ss?R.side=x.shadowSide!==null?x.shadowSide:x.side:R.side=x.shadowSide!==null?x.shadowSide:d[x.side],R.alphaMap=x.alphaMap,R.alphaTest=x.alphaToCoverage===!0?.5:x.alphaTest,R.map=x.map,R.clipShadows=x.clipShadows,R.clippingPlanes=x.clippingPlanes,R.clipIntersection=x.clipIntersection,R.displacementMap=x.displacementMap,R.displacementScale=x.displacementScale,R.displacementBias=x.displacementBias,R.wireframeLinewidth=x.wireframeLinewidth,R.linewidth=x.linewidth,E.isPointLight===!0&&R.isMeshDistanceMaterial===!0){let D=i.properties.get(R);D.light=E}return R}function v(T,x,E,I,R,L){if(T.visible===!1)return;if(T.layers.test(R)&&(T.isMesh||T.isLine||T.isPoints)&&(T.castShadow||T.receiveShadow&&L===Ss)&&(!T.frustumCulled||T.intersectsFrustum(n))){T.modelViewMatrix.multiplyMatrices(E.matrixWorldInverse,T.matrixWorld);let B=e.update(T),V=T.material;if(Array.isArray(V)){let J=B.groups;for(let G=0,z=J.length;G<z;G++){let q=J[G],Q=V[q.materialIndex];if(Q&&Q.visible){let k=S(T,Q,I,L);T.onBeforeShadow(i,T,x,E,B,k,q),i.renderBufferDirect(E,null,B,k,T,q),T.onAfterShadow(i,T,x,E,B,k,q)}}}else if(V.visible){let J=S(T,V,I,L);T.onBeforeShadow(i,T,x,E,B,J,null),i.renderBufferDirect(E,null,B,J,T,null),T.onAfterShadow(i,T,x,E,B,J,null)}}let U=T.children;for(let B=0,V=U.length;B<V;B++)v(U[B],x,E,I,R,L)}function w(T){T.target.removeEventListener("dispose",w);for(let E in c){let I=c[E],R=T.target.uuid;R in I&&(I[R].dispose(),delete I[R])}}}function Rm(i,e){function t(){let N=!1,Z=new Dt,fe=null,ye=new Dt(0,0,0,0);return{setMask:function(Re){fe!==Re&&!N&&(i.colorMask(Re,Re,Re,Re),fe=Re)},setLocked:function(Re){N=Re},setClear:function(Re,Pe,We,pe,nt){nt===!0&&(Re*=pe,Pe*=pe,We*=pe),Z.set(Re,Pe,We,pe),ye.equals(Z)===!1&&(i.clearColor(Re,Pe,We,pe),ye.copy(Z))},reset:function(){N=!1,fe=null,ye.set(-1,0,0,0)}}}function n(){let N=!1,Z=!1,fe=null,ye=null,Re=null;return{setReversed:function(Pe){if(Z!==Pe){let We=e.get("EXT_clip_control");Pe?We.clipControlEXT(We.LOWER_LEFT_EXT,We.ZERO_TO_ONE_EXT):We.clipControlEXT(We.LOWER_LEFT_EXT,We.NEGATIVE_ONE_TO_ONE_EXT),Z=Pe;let pe=Re;Re=null,this.setClear(pe)}},getReversed:function(){return Z},setTest:function(Pe){Pe?se(i.DEPTH_TEST):Se(i.DEPTH_TEST)},setMask:function(Pe){fe!==Pe&&!N&&(i.depthMask(Pe),fe=Pe)},setFunc:function(Pe){if(Z&&(Pe=Du[Pe]),ye!==Pe){switch(Pe){case Oa:i.depthFunc(i.NEVER);break;case Fa:i.depthFunc(i.ALWAYS);break;case Ba:i.depthFunc(i.LESS);break;case hs:i.depthFunc(i.LEQUAL);break;case Ha:i.depthFunc(i.EQUAL);break;case za:i.depthFunc(i.GEQUAL);break;case ka:i.depthFunc(i.GREATER);break;case Ga:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}ye=Pe}},setLocked:function(Pe){N=Pe},setClear:function(Pe){Re!==Pe&&(Re=Pe,Z&&(Pe=1-Pe),i.clearDepth(Pe))},reset:function(){N=!1,fe=null,ye=null,Re=null,Z=!1}}}function s(){let N=!1,Z=null,fe=null,ye=null,Re=null,Pe=null,We=null,pe=null,nt=null;return{setTest:function(Be){N||(Be?se(i.STENCIL_TEST):Se(i.STENCIL_TEST))},setMask:function(Be){Z!==Be&&!N&&(i.stencilMask(Be),Z=Be)},setFunc:function(Be,Ie,it){(fe!==Be||ye!==Ie||Re!==it)&&(i.stencilFunc(Be,Ie,it),fe=Be,ye=Ie,Re=it)},setOp:function(Be,Ie,it){(Pe!==Be||We!==Ie||pe!==it)&&(i.stencilOp(Be,Ie,it),Pe=Be,We=Ie,pe=it)},setLocked:function(Be){N=Be},setClear:function(Be){nt!==Be&&(i.clearStencil(Be),nt=Be)},reset:function(){N=!1,Z=null,fe=null,ye=null,Re=null,Pe=null,We=null,pe=null,nt=null}}}let r=new t,a=new n,o=new s,l={},c=new WeakMap,h={},d={},u={},f=new WeakMap,m=[],_=null,p=!1,g=null,y=null,S=null,v=null,w=null,T=null,x=null,E=new ie(0,0,0),I=0,R=!1,L=null,D=null,U=null,B=null,V=null,J=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),G=!1,z=0,q=i.getParameter(i.VERSION);q.indexOf("WebGL")!==-1?(z=parseFloat(/^WebGL (\d)/.exec(q)[1]),G=z>=1):q.indexOf("OpenGL ES")!==-1&&(z=parseFloat(/^OpenGL ES (\d)/.exec(q)[1]),G=z>=2);let Q=null,k={},he=i.getParameter(i.SCISSOR_BOX),W=i.getParameter(i.VIEWPORT),H=new Dt().fromArray(he),ne=new Dt().fromArray(W);function de(N,Z,fe,ye){let Re=new Uint8Array(4),Pe=i.createTexture();i.bindTexture(N,Pe),i.texParameteri(N,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(N,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let We=0;We<fe;We++)N===i.TEXTURE_3D||N===i.TEXTURE_2D_ARRAY?i.texImage3D(Z,0,i.RGBA,1,1,ye,0,i.RGBA,i.UNSIGNED_BYTE,Re):i.texImage2D(Z+We,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,Re);return Pe}let ce={};ce[i.TEXTURE_2D]=de(i.TEXTURE_2D,i.TEXTURE_2D,1),ce[i.TEXTURE_CUBE_MAP]=de(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),ce[i.TEXTURE_2D_ARRAY]=de(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),ce[i.TEXTURE_3D]=de(i.TEXTURE_3D,i.TEXTURE_3D,1,1),r.setClear(0,0,0,1),a.setClear(1),o.setClear(0),se(i.DEPTH_TEST),a.setFunc(hs),Ze(!1),ht(xc),se(i.CULL_FACE),Xe(si);function se(N){h[N]!==!0&&(i.enable(N),h[N]=!0)}function Se(N){h[N]!==!1&&(i.disable(N),h[N]=!1)}function qe(N,Z){return N===i.FRAMEBUFFER?u[i.DRAW_FRAMEBUFFER]===Z&&u[i.READ_FRAMEBUFFER]===Z?!1:(i.bindFramebuffer(i.FRAMEBUFFER,Z),u[i.DRAW_FRAMEBUFFER]=Z,u[i.READ_FRAMEBUFFER]=Z,!0):u[N]===Z?!1:(i.bindFramebuffer(N,Z),u[N]=Z,!0)}function _e(N){return N===i.FRAMEBUFFER&&(N=i.DRAW_FRAMEBUFFER),u[N]||null}function Ve(N,Z){let fe=m,ye=!1;if(N){fe=f.get(Z),fe===void 0&&(fe=[],f.set(Z,fe));let Re=N.textures;if(fe.length!==Re.length||fe[0]!==i.COLOR_ATTACHMENT0){for(let Pe=0,We=Re.length;Pe<We;Pe++)fe[Pe]=i.COLOR_ATTACHMENT0+Pe;fe.length=Re.length,ye=!0}}else fe[0]!==i.BACK&&(fe[0]=i.BACK,ye=!0);ye&&i.drawBuffers(fe)}function Ye(N){return _!==N?(i.useProgram(N),_=N,!0):!1}let ge={[ki]:i.FUNC_ADD,[nu]:i.FUNC_SUBTRACT,[iu]:i.FUNC_REVERSE_SUBTRACT};ge[su]=i.MIN,ge[ru]=i.MAX;let ze={[au]:i.ZERO,[ou]:i.ONE,[lu]:i.SRC_COLOR,[vc]:i.SRC_ALPHA,[pu]:i.SRC_ALPHA_SATURATE,[du]:i.DST_COLOR,[hu]:i.DST_ALPHA,[cu]:i.ONE_MINUS_SRC_COLOR,[Mc]:i.ONE_MINUS_SRC_ALPHA,[fu]:i.ONE_MINUS_DST_COLOR,[uu]:i.ONE_MINUS_DST_ALPHA,[mu]:i.CONSTANT_COLOR,[gu]:i.ONE_MINUS_CONSTANT_COLOR,[xu]:i.CONSTANT_ALPHA,[_u]:i.ONE_MINUS_CONSTANT_ALPHA};function Xe(N,Z,fe,ye,Re,Pe,We,pe,nt,Be){if(N===si){p===!0&&(Se(i.BLEND),p=!1);return}if(p===!1&&(se(i.BLEND),p=!0),N!==tu){if(N!==g||Be!==R){if((y!==ki||w!==ki)&&(i.blendEquation(i.FUNC_ADD),y=ki,w=ki),Be)switch(N){case vi:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case Xn:i.blendFunc(i.ONE,i.ONE);break;case _c:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case yc:i.blendFuncSeparate(i.DST_COLOR,i.ONE_MINUS_SRC_ALPHA,i.ZERO,i.ONE);break;default:et("WebGLState: Invalid blending: ",N);break}else switch(N){case vi:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case Xn:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE,i.ONE,i.ONE);break;case _c:et("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case yc:et("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:et("WebGLState: Invalid blending: ",N);break}S=null,v=null,T=null,x=null,E.set(0,0,0),I=0,g=N,R=Be}return}Re=Re||Z,Pe=Pe||fe,We=We||ye,(Z!==y||Re!==w)&&(i.blendEquationSeparate(ge[Z],ge[Re]),y=Z,w=Re),(fe!==S||ye!==v||Pe!==T||We!==x)&&(i.blendFuncSeparate(ze[fe],ze[ye],ze[Pe],ze[We]),S=fe,v=ye,T=Pe,x=We),(pe.equals(E)===!1||nt!==I)&&(i.blendColor(pe.r,pe.g,pe.b,nt),E.copy(pe),I=nt),g=N,R=!1}function Qe(N,Z){N.side===ln?Se(i.CULL_FACE):se(i.CULL_FACE);let fe=N.side===jt;Z&&(fe=!fe),Ze(fe),N.blending===vi&&N.transparent===!1?Xe(si):Xe(N.blending,N.blendEquation,N.blendSrc,N.blendDst,N.blendEquationAlpha,N.blendSrcAlpha,N.blendDstAlpha,N.blendColor,N.blendAlpha,N.premultipliedAlpha),a.setFunc(N.depthFunc),a.setTest(N.depthTest),a.setMask(N.depthWrite),r.setMask(N.colorWrite);let ye=N.stencilWrite;o.setTest(ye),ye&&(o.setMask(N.stencilWriteMask),o.setFunc(N.stencilFunc,N.stencilRef,N.stencilFuncMask),o.setOp(N.stencilFail,N.stencilZFail,N.stencilZPass)),vt(N.polygonOffset,N.polygonOffsetFactor,N.polygonOffsetUnits),N.alphaToCoverage===!0?se(i.SAMPLE_ALPHA_TO_COVERAGE):Se(i.SAMPLE_ALPHA_TO_COVERAGE)}function Ze(N){L!==N&&(N?i.frontFace(i.CW):i.frontFace(i.CCW),L=N)}function ht(N){N!==jh?(se(i.CULL_FACE),N!==D&&(N===xc?i.cullFace(i.BACK):N===eu?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):Se(i.CULL_FACE),D=N}function pt(N){N!==U&&(G&&i.lineWidth(N),U=N)}function vt(N,Z,fe){N?(se(i.POLYGON_OFFSET_FILL),(B!==Z||V!==fe)&&(B=Z,V=fe,a.getReversed()&&(Z=-Z,fe=-fe),i.polygonOffset(Z,fe))):Se(i.POLYGON_OFFSET_FILL)}function gt(N){N?se(i.SCISSOR_TEST):Se(i.SCISSOR_TEST)}function lt(N){N===void 0&&(N=i.TEXTURE0+J-1),Q!==N&&(i.activeTexture(N),Q=N)}function C(N,Z,fe){fe===void 0&&(Q===null?fe=i.TEXTURE0+J-1:fe=Q);let ye=k[fe];ye===void 0&&(ye={type:void 0,texture:void 0},k[fe]=ye),(ye.type!==N||ye.texture!==Z)&&(Q!==fe&&(i.activeTexture(fe),Q=fe),i.bindTexture(N,Z||ce[N]),ye.type=N,ye.texture=Z)}function De(){let N=k[Q];N!==void 0&&N.type!==void 0&&(i.bindTexture(N.type,null),N.type=void 0,N.texture=void 0)}function Te(){try{i.compressedTexImage2D(...arguments)}catch(N){et("WebGLState:",N)}}function we(){try{i.compressedTexImage3D(...arguments)}catch(N){et("WebGLState:",N)}}function le(){try{i.texSubImage2D(...arguments)}catch(N){et("WebGLState:",N)}}function at(){try{i.texSubImage3D(...arguments)}catch(N){et("WebGLState:",N)}}function Ue(){try{i.compressedTexSubImage2D(...arguments)}catch(N){et("WebGLState:",N)}}function He(){try{i.compressedTexSubImage3D(...arguments)}catch(N){et("WebGLState:",N)}}function A(){try{i.texStorage2D(...arguments)}catch(N){et("WebGLState:",N)}}function M(){try{i.texStorage3D(...arguments)}catch(N){et("WebGLState:",N)}}function X(){try{i.texImage2D(...arguments)}catch(N){et("WebGLState:",N)}}function ue(){try{i.texImage3D(...arguments)}catch(N){et("WebGLState:",N)}}function ae(N){return d[N]!==void 0?d[N]:i.getParameter(N)}function oe(N,Z){d[N]!==Z&&(i.pixelStorei(N,Z),d[N]=Z)}function ve(N){H.equals(N)===!1&&(i.scissor(N.x,N.y,N.z,N.w),H.copy(N))}function ee(N){ne.equals(N)===!1&&(i.viewport(N.x,N.y,N.z,N.w),ne.copy(N))}function te(N,Z){let fe=c.get(Z);fe===void 0&&(fe=new WeakMap,c.set(Z,fe));let ye=fe.get(N);ye===void 0&&(ye=i.getUniformBlockIndex(Z,N.name),i.uniformBlockBinding(Z,ye,ye),fe.set(N,ye))}function Me(N,Z,fe){let Re=c.get(Z).get(N);l[Re]!==fe&&(i.bindBufferBase(i.UNIFORM_BUFFER,Re,fe),l[Re]=fe)}function Oe(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),a.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),i.pixelStorei(i.PACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,!1),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,i.BROWSER_DEFAULT_WEBGL),i.pixelStorei(i.PACK_ROW_LENGTH,0),i.pixelStorei(i.PACK_SKIP_PIXELS,0),i.pixelStorei(i.PACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_ROW_LENGTH,0),i.pixelStorei(i.UNPACK_IMAGE_HEIGHT,0),i.pixelStorei(i.UNPACK_SKIP_PIXELS,0),i.pixelStorei(i.UNPACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_SKIP_IMAGES,0),h={},d={},Q=null,k={},u={},l={},f=new WeakMap,m=[],_=null,p=!1,g=null,y=null,S=null,v=null,w=null,T=null,x=null,E=new ie(0,0,0),I=0,R=!1,L=null,D=null,U=null,B=null,V=null,H.set(0,0,i.canvas.width,i.canvas.height),ne.set(0,0,i.canvas.width,i.canvas.height),r.reset(),a.reset(),o.reset()}return{buffers:{color:r,depth:a,stencil:o},enable:se,disable:Se,bindFramebuffer:qe,getBoundFramebuffer:_e,drawBuffers:Ve,useProgram:Ye,setBlending:Xe,setMaterial:Qe,setFlipSided:Ze,setCullFace:ht,setLineWidth:pt,setPolygonOffset:vt,setScissorTest:gt,activeTexture:lt,bindTexture:C,unbindTexture:De,compressedTexImage2D:Te,compressedTexImage3D:we,texImage2D:X,texImage3D:ue,pixelStorei:oe,getParameter:ae,updateUBOMapping:te,uniformBlockBinding:Me,texStorage2D:A,texStorage3D:M,texSubImage2D:le,texSubImage3D:at,compressedTexSubImage2D:Ue,compressedTexSubImage3D:He,scissor:ve,viewport:ee,reset:Oe}}function Cm(i,e,t,n,s,r,a){let o=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,l=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),c=new Ee,h=new WeakMap,d=new Set,u,f=new WeakMap,m=new Set,_=new FinalizationRegistry(A=>m.delete(A)),p=!1;try{p=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function g(A,M){return p?new OffscreenCanvas(A,M):Qs("canvas")}function y(A,M,X){let ue=1,ae=He(A);if((ae.width>X||ae.height>X)&&(ue=X/Math.max(ae.width,ae.height)),ue<1)if(typeof HTMLImageElement<"u"&&A instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&A instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&A instanceof ImageBitmap||typeof VideoFrame<"u"&&A instanceof VideoFrame){let oe=Math.floor(ue*ae.width),ve=Math.floor(ue*ae.height);u===void 0&&(u=g(oe,ve));let ee=M?g(oe,ve):u;return ee.width=oe,ee.height=ve,ee.getContext("2d").drawImage(A,0,0,oe,ve),Je("WebGLRenderer: Texture has been resized from ("+ae.width+"x"+ae.height+") to ("+oe+"x"+ve+")."),ee}else return"data"in A&&Je("WebGLRenderer: Image in DataTexture is too big ("+ae.width+"x"+ae.height+")."),A;return A}function S(A){return A.type===mn&&(e.has("OES_texture_float_linear")===!1||e.has("EXT_color_buffer_float")===!1)?!1:A.generateMipmaps}function v(A){i.generateMipmap(A)}function w(A){return A.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:A.isWebGL3DRenderTarget?i.TEXTURE_3D:A.isWebGLArrayRenderTarget||A.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function T(A,M,X,ue,ae,oe=!1){if(A!==null){if(i[A]!==void 0)return i[A];Je("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+A+"'")}let ve;ue&&(ve=e.get("EXT_texture_norm16"),ve||Je("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let ee=M;if(M===i.RED&&(X===i.FLOAT&&(ee=i.R32F),X===i.HALF_FLOAT&&(ee=i.R16F),X===i.UNSIGNED_BYTE&&(ee=i.R8),X===i.UNSIGNED_SHORT&&ve&&(ee=ve.R16_EXT),X===i.SHORT&&ve&&(ee=ve.R16_SNORM_EXT)),M===i.RED_INTEGER&&(X===i.UNSIGNED_BYTE&&(ee=i.R8UI),X===i.UNSIGNED_SHORT&&(ee=i.R16UI),X===i.UNSIGNED_INT&&(ee=i.R32UI),X===i.BYTE&&(ee=i.R8I),X===i.SHORT&&(ee=i.R16I),X===i.INT&&(ee=i.R32I)),M===i.RG&&(X===i.FLOAT&&(ee=i.RG32F),X===i.HALF_FLOAT&&(ee=i.RG16F),X===i.UNSIGNED_BYTE&&(ee=i.RG8),X===i.UNSIGNED_SHORT&&ve&&(ee=ve.RG16_EXT),X===i.SHORT&&ve&&(ee=ve.RG16_SNORM_EXT)),M===i.RG_INTEGER&&(X===i.UNSIGNED_BYTE&&(ee=i.RG8UI),X===i.UNSIGNED_SHORT&&(ee=i.RG16UI),X===i.UNSIGNED_INT&&(ee=i.RG32UI),X===i.BYTE&&(ee=i.RG8I),X===i.SHORT&&(ee=i.RG16I),X===i.INT&&(ee=i.RG32I)),M===i.RGB_INTEGER&&(X===i.UNSIGNED_BYTE&&(ee=i.RGB8UI),X===i.UNSIGNED_SHORT&&(ee=i.RGB16UI),X===i.UNSIGNED_INT&&(ee=i.RGB32UI),X===i.BYTE&&(ee=i.RGB8I),X===i.SHORT&&(ee=i.RGB16I),X===i.INT&&(ee=i.RGB32I)),M===i.RGBA_INTEGER&&(X===i.UNSIGNED_BYTE&&(ee=i.RGBA8UI),X===i.UNSIGNED_SHORT&&(ee=i.RGBA16UI),X===i.UNSIGNED_INT&&(ee=i.RGBA32UI),X===i.BYTE&&(ee=i.RGBA8I),X===i.SHORT&&(ee=i.RGBA16I),X===i.INT&&(ee=i.RGBA32I)),M===i.RGB&&(X===i.UNSIGNED_SHORT&&ve&&(ee=ve.RGB16_EXT),X===i.SHORT&&ve&&(ee=ve.RGB16_SNORM_EXT),X===i.UNSIGNED_INT_5_9_9_9_REV&&(ee=i.RGB9_E5),X===i.UNSIGNED_INT_10F_11F_11F_REV&&(ee=i.R11F_G11F_B10F)),M===i.RGBA){let te=oe?Js:_t.getTransfer(ae);X===i.FLOAT&&(ee=i.RGBA32F),X===i.HALF_FLOAT&&(ee=i.RGBA16F),X===i.UNSIGNED_BYTE&&(ee=te===wt?i.SRGB8_ALPHA8:i.RGBA8),X===i.UNSIGNED_SHORT&&ve&&(ee=ve.RGBA16_EXT),X===i.SHORT&&ve&&(ee=ve.RGBA16_SNORM_EXT),X===i.UNSIGNED_SHORT_4_4_4_4&&(ee=i.RGBA4),X===i.UNSIGNED_SHORT_5_5_5_1&&(ee=i.RGB5_A1)}return(ee===i.R16F||ee===i.R32F||ee===i.RG16F||ee===i.RG32F||ee===i.RGBA16F||ee===i.RGBA32F)&&e.get("EXT_color_buffer_float"),ee}function x(A,M){let X;return A?M===null||M===Cn||M===Wi?X=i.DEPTH24_STENCIL8:M===mn?X=i.DEPTH32F_STENCIL8:M===bs&&(X=i.DEPTH24_STENCIL8,Je("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):M===null||M===Cn||M===Wi?X=i.DEPTH_COMPONENT24:M===mn?X=i.DEPTH_COMPONENT32F:M===bs&&(X=i.DEPTH_COMPONENT16),X}function E(A,M){return S(A)===!0||A.isFramebufferTexture&&A.minFilter!==kt&&A.minFilter!==Qt?Math.log2(Math.max(M.width,M.height))+1:A.mipmaps.length>0?A.mipmaps.length:A.isCompressedTexture&&Array.isArray(A.image)?M.mipmaps.length:1}function I(A){let M=new WeakRef(A);n.get(A).__ref=M,m.add(M),_.register(A,M,M)}function R(A){let M=n.get(A).__ref;M!==void 0&&(m.delete(M),_.unregister(M))}function L(A){U(A.target)}function D(A){B(A.target)}function U(A){A.removeEventListener("dispose",L),R(A),J(A),A.isVideoTexture&&h.delete(A),A.isHTMLTexture&&d.delete(A)}function B(A){A.removeEventListener("dispose",D),R(A),z(A)}function V(){for(let A of m){let M=A.deref();M!==void 0&&(M.isRenderTarget===!0?B(M):U(M))}m.clear(),d.clear()}function J(A){let M=n.get(A);if(M.__webglInit===void 0)return;let X=A.source,ue=f.get(X);if(ue){let ae=ue[M.__cacheKey];ae.usedTimes--,ae.usedTimes===0&&G(A),Object.keys(ue).length===0&&f.delete(X)}n.remove(A)}function G(A){let M=n.get(A);i.deleteTexture(M.__webglTexture);let X=A.source,ue=f.get(X);delete ue[M.__cacheKey],a.memory.textures--}function z(A){let M=n.get(A);M.__depthDisposeCallback&&M.__depthDisposeCallback();let X=A.depthTexture;if(X&&X.renderTarget===A&&U(X),A.isWebGLCubeRenderTarget)for(let ae=0;ae<6;ae++){if(Array.isArray(M.__webglFramebuffer[ae]))for(let oe=0;oe<M.__webglFramebuffer[ae].length;oe++)i.deleteFramebuffer(M.__webglFramebuffer[ae][oe]);else i.deleteFramebuffer(M.__webglFramebuffer[ae]);M.__webglDepthbuffer&&i.deleteRenderbuffer(M.__webglDepthbuffer[ae])}else{if(Array.isArray(M.__webglFramebuffer))for(let ae=0;ae<M.__webglFramebuffer.length;ae++)i.deleteFramebuffer(M.__webglFramebuffer[ae]);else i.deleteFramebuffer(M.__webglFramebuffer);if(M.__webglDepthbuffer&&i.deleteRenderbuffer(M.__webglDepthbuffer),M.__webglMultisampledFramebuffer&&i.deleteFramebuffer(M.__webglMultisampledFramebuffer),M.__webglColorRenderbuffer)for(let ae=0;ae<M.__webglColorRenderbuffer.length;ae++)M.__webglColorRenderbuffer[ae]&&i.deleteRenderbuffer(M.__webglColorRenderbuffer[ae]);M.__webglDepthRenderbuffer&&i.deleteRenderbuffer(M.__webglDepthRenderbuffer)}let ue=A.textures;for(let ae=0,oe=ue.length;ae<oe;ae++){let ve=n.get(ue[ae]);ve.__webglTexture&&(i.deleteTexture(ve.__webglTexture),a.memory.textures--),n.remove(ue[ae])}n.remove(A)}let q=0;function Q(){q=0}function k(){return q}function he(A){q=A}function W(){let A=q;return A>=s.maxTextures&&Je("WebGLTextures: Trying to use "+(A+1)+" texture units while this GPU supports only "+s.maxTextures),q+=1,A}function H(A){let M=[];return M.push(A.wrapS),M.push(A.wrapT),M.push(A.wrapR||0),M.push(A.magFilter),M.push(A.minFilter),M.push(A.anisotropy),M.push(A.internalFormat),M.push(A.format),M.push(A.type),M.push(A.generateMipmaps),M.push(A.mipmapsAutoUpdate),M.push(A.premultiplyAlpha),M.push(A.flipY),M.push(A.unpackAlignment),M.push(A.colorSpace),M.join()}function ne(A,M){let X=n.get(A);if(A.isVideoTexture&&at(A),A.isRenderTargetTexture===!1&&A.isExternalTexture!==!0&&A.version>0&&X.__version!==A.version){let ue=A.image;if(ue===null)Je("WebGLRenderer: Texture marked for update but no image data found.");else if(ue.complete===!1)Je("WebGLRenderer: Texture marked for update but image is incomplete");else{Xe(X,A,M);return}}else A.isExternalTexture&&(X.__webglTexture=A.sourceTexture?A.sourceTexture:null);t.bindTexture(i.TEXTURE_2D,X.__webglTexture,i.TEXTURE0+M)}function de(A,M){let X=n.get(A);if(A.isRenderTargetTexture===!1&&A.version>0&&X.__version!==A.version){Xe(X,A,M);return}else A.isExternalTexture&&(X.__webglTexture=A.sourceTexture?A.sourceTexture:null);t.bindTexture(i.TEXTURE_2D_ARRAY,X.__webglTexture,i.TEXTURE0+M)}function ce(A,M){let X=n.get(A);if(A.isRenderTargetTexture===!1&&A.version>0&&X.__version!==A.version){Xe(X,A,M);return}t.bindTexture(i.TEXTURE_3D,X.__webglTexture,i.TEXTURE0+M)}function se(A,M){let X=n.get(A);if(A.version>0&&X.__version!==A.version){Qe(X,A,M);return}t.bindTexture(i.TEXTURE_CUBE_MAP,X.__webglTexture,i.TEXTURE0+M)}let Se={[Jt]:i.REPEAT,[dn]:i.CLAMP_TO_EDGE,[Va]:i.MIRRORED_REPEAT},qe={[kt]:i.NEAREST,[So]:i.NEAREST_MIPMAP_NEAREST,[Ec]:i.NEAREST_MIPMAP_LINEAR,[Qt]:i.LINEAR,[Mu]:i.LINEAR_MIPMAP_NEAREST,[ai]:i.LINEAR_MIPMAP_LINEAR},_e={[Tu]:i.NEVER,[Nc]:i.ALWAYS,[wu]:i.LESS,[Ic]:i.LEQUAL,[Au]:i.EQUAL,[Lc]:i.GEQUAL,[Ru]:i.GREATER,[Cu]:i.NOTEQUAL};function Ve(A,M){let X=M.magFilter,ue=M.minFilter;if(M.type===mn&&M.format!==Hn&&M.format!==qn&&e.has("OES_texture_float_linear")===!1&&((X!==kt||ue!==kt&&ue!==So)&&yn("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),X=kt,ue=ue!==kt&&ue!==Qt&&M.mipmaps.length>0?So:kt),i.texParameteri(A,i.TEXTURE_WRAP_S,Se[M.wrapS]),i.texParameteri(A,i.TEXTURE_WRAP_T,Se[M.wrapT]),(A===i.TEXTURE_3D||A===i.TEXTURE_2D_ARRAY)&&i.texParameteri(A,i.TEXTURE_WRAP_R,Se[M.wrapR]),i.texParameteri(A,i.TEXTURE_MAG_FILTER,qe[X]),i.texParameteri(A,i.TEXTURE_MIN_FILTER,qe[ue]),M.compareFunction&&(i.texParameteri(A,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(A,i.TEXTURE_COMPARE_FUNC,_e[M.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){if(M.magFilter===kt||M.minFilter!==Ec&&M.minFilter!==ai||M.type===mn&&e.has("OES_texture_float_linear")===!1)return;if(M.anisotropy>1||n.get(M).__currentAnisotropy){let ae=e.get("EXT_texture_filter_anisotropic");i.texParameterf(A,ae.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(M.anisotropy,s.getMaxAnisotropy())),n.get(M).__currentAnisotropy=M.anisotropy}}}function Ye(A,M){let X=!1;A.__webglInit===void 0&&(A.__webglInit=!0,M.addEventListener("dispose",L),I(M));let ue=M.source,ae=f.get(ue);ae===void 0&&(ae={},f.set(ue,ae));let oe=H(M);if(oe!==A.__cacheKey){ae[oe]===void 0&&(ae[oe]={texture:i.createTexture(),usedTimes:0},a.memory.textures++,X=!0),ae[oe].usedTimes++;let ve=ae[A.__cacheKey];ve!==void 0&&(ae[A.__cacheKey].usedTimes--,ve.usedTimes===0&&G(M)),A.__cacheKey=oe,A.__webglTexture=ae[oe].texture}return X}function ge(A,M,X){return Math.floor(Math.floor(A/X)/M)}function ze(A,M,X,ue){let oe=A.updateRanges;if(oe.length===0)t.texSubImage2D(i.TEXTURE_2D,0,0,0,M.width,M.height,X,ue,M.data);else{oe.sort((Oe,N)=>Oe.start-N.start);let ve=0;for(let Oe=1;Oe<oe.length;Oe++){let N=oe[ve],Z=oe[Oe],fe=N.start+N.count,ye=ge(Z.start,M.width,4),Re=ge(N.start,M.width,4);Z.start<=fe+1&&ye===Re&&ge(Z.start+Z.count-1,M.width,4)===ye?N.count=Math.max(N.count,Z.start+Z.count-N.start):(++ve,oe[ve]=Z)}oe.length=ve+1;let ee=t.getParameter(i.UNPACK_ROW_LENGTH),te=t.getParameter(i.UNPACK_SKIP_PIXELS),Me=t.getParameter(i.UNPACK_SKIP_ROWS);t.pixelStorei(i.UNPACK_ROW_LENGTH,M.width);for(let Oe=0,N=oe.length;Oe<N;Oe++){let Z=oe[Oe],fe=Math.floor(Z.start/4),ye=Math.ceil(Z.count/4),Re=fe%M.width,Pe=Math.floor(fe/M.width),We=ye,pe=1;t.pixelStorei(i.UNPACK_SKIP_PIXELS,Re),t.pixelStorei(i.UNPACK_SKIP_ROWS,Pe),t.texSubImage2D(i.TEXTURE_2D,0,Re,Pe,We,pe,X,ue,M.data)}A.clearUpdateRanges(),t.pixelStorei(i.UNPACK_ROW_LENGTH,ee),t.pixelStorei(i.UNPACK_SKIP_PIXELS,te),t.pixelStorei(i.UNPACK_SKIP_ROWS,Me)}}function Xe(A,M,X){let ue=i.TEXTURE_2D;(M.isDataArrayTexture||M.isCompressedArrayTexture)&&(ue=i.TEXTURE_2D_ARRAY),M.isData3DTexture&&(ue=i.TEXTURE_3D);let ae=Ye(A,M),oe=M.source;t.bindTexture(ue,A.__webglTexture,i.TEXTURE0+X);let ve=n.get(oe);if(oe.version!==ve.__version||ae===!0){if(t.activeTexture(i.TEXTURE0+X),(typeof ImageBitmap<"u"&&M.image instanceof ImageBitmap)===!1){let pe=_t.getPrimaries(_t.workingColorSpace),nt=M.colorSpace===oi?null:_t.getPrimaries(M.colorSpace),Be=M.colorSpace===oi||pe===nt?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,M.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,M.premultiplyAlpha),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Be)}t.pixelStorei(i.UNPACK_ALIGNMENT,M.unpackAlignment);let te=y(M.image,!1,s.maxTextureSize);te=Ue(M,te);let Me=r.convert(M.format,M.colorSpace),Oe=r.convert(M.type),N=T(M.internalFormat,Me,Oe,M.normalized,M.colorSpace,M.isVideoTexture);Ve(ue,M);let Z,fe=M.mipmaps,ye=M.isVideoTexture!==!0,Re=ve.__version===void 0||ae===!0,Pe=oe.dataReady,We=E(M,te);if(M.isDepthTexture)N=x(M.format===qn,M.type),Re&&(ye?t.texStorage2D(i.TEXTURE_2D,1,N,te.width,te.height):t.texImage2D(i.TEXTURE_2D,0,N,te.width,te.height,0,Me,Oe,null));else if(M.isDataTexture)if(fe.length>0){ye&&Re&&t.texStorage2D(i.TEXTURE_2D,We,N,fe[0].width,fe[0].height);for(let pe=0,nt=fe.length;pe<nt;pe++)Z=fe[pe],ye?Pe&&t.texSubImage2D(i.TEXTURE_2D,pe,0,0,Z.width,Z.height,Me,Oe,Z.data):t.texImage2D(i.TEXTURE_2D,pe,N,Z.width,Z.height,0,Me,Oe,Z.data);M.generateMipmaps=!1}else ye?(Re&&t.texStorage2D(i.TEXTURE_2D,We,N,te.width,te.height),Pe&&ze(M,te,Me,Oe)):t.texImage2D(i.TEXTURE_2D,0,N,te.width,te.height,0,Me,Oe,te.data);else if(M.isCompressedTexture)if(M.isCompressedArrayTexture){ye&&Re&&t.texStorage3D(i.TEXTURE_2D_ARRAY,We,N,fe[0].width,fe[0].height,te.depth);for(let pe=0,nt=fe.length;pe<nt;pe++)if(Z=fe[pe],M.format!==Pn)if(Me!==null)if(ye){if(Pe)if(M.layerUpdates.size>0){let Be=Gc(Z.width,Z.height,M.format,M.type);for(let Ie of M.layerUpdates){let it=Z.data.subarray(Ie*Be/Z.data.BYTES_PER_ELEMENT,(Ie+1)*Be/Z.data.BYTES_PER_ELEMENT);t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,pe,0,0,Ie,Z.width,Z.height,1,Me,it)}}else t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,pe,0,0,0,Z.width,Z.height,te.depth,Me,Z.data)}else t.compressedTexImage3D(i.TEXTURE_2D_ARRAY,pe,N,Z.width,Z.height,te.depth,0,Z.data,0,0);else Je("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else ye?Pe&&t.texSubImage3D(i.TEXTURE_2D_ARRAY,pe,0,0,0,Z.width,Z.height,te.depth,Me,Oe,Z.data):t.texImage3D(i.TEXTURE_2D_ARRAY,pe,N,Z.width,Z.height,te.depth,0,Me,Oe,Z.data);M.layerUpdates.size>0&&M.clearLayerUpdates()}else{ye&&Re&&t.texStorage2D(i.TEXTURE_2D,We,N,fe[0].width,fe[0].height);for(let pe=0,nt=fe.length;pe<nt;pe++)Z=fe[pe],M.format!==Pn?Me!==null?ye?Pe&&t.compressedTexSubImage2D(i.TEXTURE_2D,pe,0,0,Z.width,Z.height,Me,Z.data):t.compressedTexImage2D(i.TEXTURE_2D,pe,N,Z.width,Z.height,0,Z.data):Je("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):ye?Pe&&t.texSubImage2D(i.TEXTURE_2D,pe,0,0,Z.width,Z.height,Me,Oe,Z.data):t.texImage2D(i.TEXTURE_2D,pe,N,Z.width,Z.height,0,Me,Oe,Z.data)}else if(M.isDataArrayTexture)if(ye){if(Re&&t.texStorage3D(i.TEXTURE_2D_ARRAY,We,N,te.width,te.height,te.depth),Pe)if(M.layerUpdates.size>0){let pe=Gc(te.width,te.height,M.format,M.type);for(let nt of M.layerUpdates){let Be=te.data.subarray(nt*pe/te.data.BYTES_PER_ELEMENT,(nt+1)*pe/te.data.BYTES_PER_ELEMENT);t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,nt,te.width,te.height,1,Me,Oe,Be)}M.clearLayerUpdates()}else t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,te.width,te.height,te.depth,Me,Oe,te.data)}else t.texImage3D(i.TEXTURE_2D_ARRAY,0,N,te.width,te.height,te.depth,0,Me,Oe,te.data);else if(M.isData3DTexture)ye?(Re&&t.texStorage3D(i.TEXTURE_3D,We,N,te.width,te.height,te.depth),Pe&&t.texSubImage3D(i.TEXTURE_3D,0,0,0,0,te.width,te.height,te.depth,Me,Oe,te.data)):t.texImage3D(i.TEXTURE_3D,0,N,te.width,te.height,te.depth,0,Me,Oe,te.data);else if(M.isFramebufferTexture){if(Re)if(ye)t.texStorage2D(i.TEXTURE_2D,We,N,te.width,te.height);else{let pe=te.width,nt=te.height;for(let Be=0;Be<We;Be++)t.texImage2D(i.TEXTURE_2D,Be,N,pe,nt,0,Me,Oe,null),pe>>=1,nt>>=1}}else if(M.isHTMLTexture){if(typeof i.texElementSubImage2D=="function"){let pe=i.canvas;if(pe.getAttribute("content")!=="drawable"&&pe.setAttribute("content","drawable"),te.hasAttribute("drawable")||te.setAttribute("drawable",""),te.parentNode!==pe){pe.appendChild(te),d.add(M),pe.onpaint=it=>{let Ht=it.changedElements;for(let on of d)Ht.includes(on.image)&&(on.needsUpdate=!0)},pe.requestPaint();return}let nt;try{nt=pe.getElementImageDefaultSize(te)}catch(it){if(it.name!=="InvalidStateError")throw it;pe.requestPaint();return}let Be=Math.ceil(nt.width),Ie=Math.ceil(nt.height);if(Be===0||Ie===0)return;(Re||A.__width!==Be||A.__height!==Ie)&&(t.texImage2D(i.TEXTURE_2D,0,i.RGBA8,Be,Ie,0,i.RGBA,i.UNSIGNED_BYTE,null),A.__width=Be,A.__height=Ie),i.texElementSubImage2D(i.TEXTURE_2D,0,0,0,te,{width:Be,height:Ie}),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_MIN_FILTER,i.LINEAR),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE)}}else if(fe.length>0){if(ye&&Re){let pe=He(fe[0]);t.texStorage2D(i.TEXTURE_2D,We,N,pe.width,pe.height)}for(let pe=0,nt=fe.length;pe<nt;pe++)Z=fe[pe],ye?Pe&&t.texSubImage2D(i.TEXTURE_2D,pe,0,0,Me,Oe,Z):t.texImage2D(i.TEXTURE_2D,pe,N,Me,Oe,Z);M.generateMipmaps=!1}else if(ye){if(Re){let pe=He(te);t.texStorage2D(i.TEXTURE_2D,We,N,pe.width,pe.height)}Pe&&t.texSubImage2D(i.TEXTURE_2D,0,0,0,Me,Oe,te)}else t.texImage2D(i.TEXTURE_2D,0,N,Me,Oe,te);S(M)&&M.mipmapsAutoUpdate===!0&&v(ue),ve.__version=oe.version,M.onUpdate&&M.onUpdate(M)}A.__version=M.version}function Qe(A,M,X){if(M.image.length!==6)return;let ue=Ye(A,M),ae=M.source;t.bindTexture(i.TEXTURE_CUBE_MAP,A.__webglTexture,i.TEXTURE0+X);let oe=n.get(ae);if(ae.version!==oe.__version||ue===!0){t.activeTexture(i.TEXTURE0+X);let ve=_t.getPrimaries(_t.workingColorSpace),ee=M.colorSpace===oi?null:_t.getPrimaries(M.colorSpace),te=M.colorSpace===oi||ve===ee?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,M.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,M.premultiplyAlpha),t.pixelStorei(i.UNPACK_ALIGNMENT,M.unpackAlignment),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,te);let Me=M.isCompressedTexture||M.image[0].isCompressedTexture,Oe=M.image[0]&&M.image[0].isDataTexture,N=[];for(let Ie=0;Ie<6;Ie++)!Me&&!Oe?N[Ie]=y(M.image[Ie],!0,s.maxCubemapSize):N[Ie]=Oe?M.image[Ie].image:M.image[Ie],N[Ie]=Ue(M,N[Ie]);let Z=N[0],fe=r.convert(M.format,M.colorSpace),ye=r.convert(M.type),Re=T(M.internalFormat,fe,ye,M.normalized,M.colorSpace),Pe=M.isVideoTexture!==!0,We=oe.__version===void 0||ue===!0,pe=ae.dataReady,nt=E(M,Z);Ve(i.TEXTURE_CUBE_MAP,M);let Be;if(M.isDepthTexture){if(Re=x(M.format===qn,M.type),We)if(Pe)t.texStorage2D(i.TEXTURE_CUBE_MAP,1,Re,Z.width,Z.height);else for(let Ie=0;Ie<6;Ie++)t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,0,Re,Z.width,Z.height,0,fe,ye,null)}else if(Me){Pe&&We&&t.texStorage2D(i.TEXTURE_CUBE_MAP,nt,Re,Z.width,Z.height);for(let Ie=0;Ie<6;Ie++){Be=N[Ie].mipmaps;for(let it=0;it<Be.length;it++){let Ht=Be[it];M.format!==Pn?fe!==null?Pe?pe&&t.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,it,0,0,Ht.width,Ht.height,fe,Ht.data):t.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,it,Re,Ht.width,Ht.height,0,Ht.data):Je("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):Pe?pe&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,it,0,0,Ht.width,Ht.height,fe,ye,Ht.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,it,Re,Ht.width,Ht.height,0,fe,ye,Ht.data)}}}else{if(Be=M.mipmaps,Pe&&We){Be.length>0&&nt++;let Ie=He(N[0]);t.texStorage2D(i.TEXTURE_CUBE_MAP,nt,Re,Ie.width,Ie.height)}for(let Ie=0;Ie<6;Ie++)if(Oe){Pe?pe&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,0,0,0,N[Ie].width,N[Ie].height,fe,ye,N[Ie].data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,0,Re,N[Ie].width,N[Ie].height,0,fe,ye,N[Ie].data);for(let it=0;it<Be.length;it++){let on=Be[it].image[Ie].image;Pe?pe&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,it+1,0,0,on.width,on.height,fe,ye,on.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,it+1,Re,on.width,on.height,0,fe,ye,on.data)}}else{Pe?pe&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,0,0,0,fe,ye,N[Ie]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,0,Re,fe,ye,N[Ie]);for(let it=0;it<Be.length;it++){let Ht=Be[it];Pe?pe&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,it+1,0,0,fe,ye,Ht.image[Ie]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Ie,it+1,Re,fe,ye,Ht.image[Ie])}}}S(M)&&M.mipmapsAutoUpdate===!0&&v(i.TEXTURE_CUBE_MAP),oe.__version=ae.version,M.onUpdate&&M.onUpdate(M)}A.__version=M.version}function Ze(A,M,X,ue,ae,oe){let ve=r.convert(X.format,X.colorSpace),ee=r.convert(X.type),te=T(X.internalFormat,ve,ee,X.normalized,X.colorSpace),Me=n.get(M),Oe=n.get(X);if(Oe.__renderTarget=M,!Me.__hasExternalTextures){let N=Math.max(1,M.width>>oe),Z=Math.max(1,M.height>>oe);ae===i.TEXTURE_3D||ae===i.TEXTURE_2D_ARRAY?t.texImage3D(ae,oe,te,N,Z,M.depth,0,ve,ee,null):t.texImage2D(ae,oe,te,N,Z,0,ve,ee,null)}t.bindFramebuffer(i.FRAMEBUFFER,A),le(M)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ue,ae,Oe.__webglTexture,0,we(M)):(ae===i.TEXTURE_2D||ae>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&ae<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,ue,ae,Oe.__webglTexture,oe),t.bindFramebuffer(i.FRAMEBUFFER,null)}function ht(A,M,X){if(i.bindRenderbuffer(i.RENDERBUFFER,A),M.depthBuffer){let ue=M.depthTexture,ae=ue&&ue.isDepthTexture?ue.type:null,oe=x(M.stencilBuffer,ae),ve=M.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;le(M)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,we(M),oe,M.width,M.height):X?i.renderbufferStorageMultisample(i.RENDERBUFFER,we(M),oe,M.width,M.height):i.renderbufferStorage(i.RENDERBUFFER,oe,M.width,M.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,ve,i.RENDERBUFFER,A)}else{let ue=M.textures;for(let ae=0;ae<ue.length;ae++){let oe=ue[ae],ve=r.convert(oe.format,oe.colorSpace),ee=r.convert(oe.type),te=T(oe.internalFormat,ve,ee,oe.normalized,oe.colorSpace);le(M)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,we(M),te,M.width,M.height):X?i.renderbufferStorageMultisample(i.RENDERBUFFER,we(M),te,M.width,M.height):i.renderbufferStorage(i.RENDERBUFFER,te,M.width,M.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function pt(A,M,X){let ue=M.isWebGLCubeRenderTarget===!0;if(t.bindFramebuffer(i.FRAMEBUFFER,A),!(M.depthTexture&&M.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let ae=n.get(M.depthTexture);ae.__renderTarget=M;let oe=ue?M.depthTexture.image[0]:M.depthTexture.image;(!ae.__webglTexture||oe.width!==M.width||oe.height!==M.height)&&(oe.width=M.width,oe.height=M.height,M.depthTexture.needsUpdate=!0),ue?se(M.depthTexture,0):ne(M.depthTexture,0);let ve=ae.__webglTexture,ee=we(M),te=ue?i.TEXTURE_CUBE_MAP_POSITIVE_X+X:i.TEXTURE_2D,Me=M.depthTexture.format===qn?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;if(M.depthTexture.format===Hn)le(M)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,Me,te,ve,0,ee):i.framebufferTexture2D(i.FRAMEBUFFER,Me,te,ve,0);else if(M.depthTexture.format===qn)le(M)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,Me,te,ve,0,ee):i.framebufferTexture2D(i.FRAMEBUFFER,Me,te,ve,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function vt(A){let M=n.get(A),X=A.isWebGLCubeRenderTarget===!0;if(M.__boundDepthTexture!==A.depthTexture){let ue=A.depthTexture;if(M.__depthDisposeCallback&&M.__depthDisposeCallback(),ue){let ae=()=>{delete M.__boundDepthTexture,delete M.__depthDisposeCallback,ue.removeEventListener("dispose",ae)};ue.addEventListener("dispose",ae),M.__depthDisposeCallback=ae}M.__boundDepthTexture=ue}if(A.depthTexture&&!M.__autoAllocateDepthBuffer)if(X)for(let ue=0;ue<6;ue++)pt(M.__webglFramebuffer[ue],A,ue);else A.texture.mipmaps.length>0?pt(M.__webglFramebuffer[0],A,0):pt(M.__webglFramebuffer,A,0);else if(X){M.__webglDepthbuffer=[];for(let ue=0;ue<6;ue++)if(t.bindFramebuffer(i.FRAMEBUFFER,M.__webglFramebuffer[ue]),M.__webglDepthbuffer[ue]===void 0)M.__webglDepthbuffer[ue]=i.createRenderbuffer(),ht(M.__webglDepthbuffer[ue],A,!1);else{let ae=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,oe=M.__webglDepthbuffer[ue];i.bindRenderbuffer(i.RENDERBUFFER,oe),i.framebufferRenderbuffer(i.FRAMEBUFFER,ae,i.RENDERBUFFER,oe)}}else if(A.texture.mipmaps.length>0?t.bindFramebuffer(i.FRAMEBUFFER,M.__webglFramebuffer[0]):t.bindFramebuffer(i.FRAMEBUFFER,M.__webglFramebuffer),M.__webglDepthbuffer===void 0)M.__webglDepthbuffer=i.createRenderbuffer(),ht(M.__webglDepthbuffer,A,!1);else{let ae=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,oe=M.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,oe),i.framebufferRenderbuffer(i.FRAMEBUFFER,ae,i.RENDERBUFFER,oe)}t.bindFramebuffer(i.FRAMEBUFFER,null)}function gt(A,M,X){let ue=n.get(A);M!==void 0&&Ze(ue.__webglFramebuffer,A,A.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),X!==void 0&&vt(A)}function lt(A){let M=A.texture,X=n.get(A),ue=n.get(M);A.addEventListener("dispose",D),I(A);let ae=A.textures,oe=A.isWebGLCubeRenderTarget===!0,ve=ae.length>1;if(ve||(ue.__webglTexture===void 0&&(ue.__webglTexture=i.createTexture()),ue.__version=M.version,a.memory.textures++),oe){X.__webglFramebuffer=[];for(let ee=0;ee<6;ee++)if(M.mipmaps.length>0){X.__webglFramebuffer[ee]=[];for(let te=0;te<M.mipmaps.length;te++)X.__webglFramebuffer[ee][te]=i.createFramebuffer()}else X.__webglFramebuffer[ee]=i.createFramebuffer()}else{if(M.mipmaps.length>0){X.__webglFramebuffer=[];for(let ee=0;ee<M.mipmaps.length;ee++)X.__webglFramebuffer[ee]=i.createFramebuffer()}else X.__webglFramebuffer=i.createFramebuffer();if(ve)for(let ee=0,te=ae.length;ee<te;ee++){let Me=n.get(ae[ee]);Me.__webglTexture===void 0&&(Me.__webglTexture=i.createTexture(),a.memory.textures++)}if(A.samples>0&&le(A)===!1){X.__webglMultisampledFramebuffer=i.createFramebuffer(),X.__webglColorRenderbuffer=[],t.bindFramebuffer(i.FRAMEBUFFER,X.__webglMultisampledFramebuffer);for(let ee=0;ee<ae.length;ee++){let te=ae[ee];X.__webglColorRenderbuffer[ee]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,X.__webglColorRenderbuffer[ee]);let Me=r.convert(te.format,te.colorSpace),Oe=r.convert(te.type),N=T(te.internalFormat,Me,Oe,te.normalized,te.colorSpace,A.isXRRenderTarget===!0),Z=we(A);i.renderbufferStorageMultisample(i.RENDERBUFFER,Z,N,A.width,A.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+ee,i.RENDERBUFFER,X.__webglColorRenderbuffer[ee])}i.bindRenderbuffer(i.RENDERBUFFER,null),A.depthBuffer&&(X.__webglDepthRenderbuffer=i.createRenderbuffer(),ht(X.__webglDepthRenderbuffer,A,!0)),t.bindFramebuffer(i.FRAMEBUFFER,null)}}if(oe){t.bindTexture(i.TEXTURE_CUBE_MAP,ue.__webglTexture),Ve(i.TEXTURE_CUBE_MAP,M);for(let ee=0;ee<6;ee++)if(M.mipmaps.length>0)for(let te=0;te<M.mipmaps.length;te++)Ze(X.__webglFramebuffer[ee][te],A,M,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+ee,te);else Ze(X.__webglFramebuffer[ee],A,M,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+ee,0);S(M)?v(i.TEXTURE_CUBE_MAP):M.mipmaps.length>0&&i.texParameteri(i.TEXTURE_CUBE_MAP,i.TEXTURE_MAX_LEVEL,M.mipmaps.length-1),t.unbindTexture()}else if(ve){for(let ee=0,te=ae.length;ee<te;ee++){let Me=ae[ee],Oe=n.get(Me),N=i.TEXTURE_2D;(A.isWebGL3DRenderTarget||A.isWebGLArrayRenderTarget)&&(N=A.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(N,Oe.__webglTexture),Ve(N,Me),Ze(X.__webglFramebuffer,A,Me,i.COLOR_ATTACHMENT0+ee,N,0),S(Me)&&v(N)}t.unbindTexture()}else{let ee=i.TEXTURE_2D;if((A.isWebGL3DRenderTarget||A.isWebGLArrayRenderTarget)&&(ee=A.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(ee,ue.__webglTexture),Ve(ee,M),M.mipmaps.length>0)for(let te=0;te<M.mipmaps.length;te++)Ze(X.__webglFramebuffer[te],A,M,i.COLOR_ATTACHMENT0,ee,te);else Ze(X.__webglFramebuffer,A,M,i.COLOR_ATTACHMENT0,ee,0);S(M)?v(ee):M.mipmaps.length>0&&i.texParameteri(ee,i.TEXTURE_MAX_LEVEL,M.mipmaps.length-1),t.unbindTexture()}A.depthBuffer&&vt(A)}function C(A){let M=A.textures;for(let X=0,ue=M.length;X<ue;X++){let ae=M[X];if(S(ae)&&ae.mipmapsAutoUpdate===!0){let oe=w(A),ve=n.get(ae).__webglTexture;t.bindTexture(oe,ve),v(oe),t.unbindTexture()}}}let De=[];function Te(A){if(A.samples>0){if(le(A)===!1){let M=A.textures,X=A.width,ue=A.height,ae=i.COLOR_BUFFER_BIT,oe=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ve=n.get(A),ee=M.length>1;if(ee)for(let Me=0;Me<M.length;Me++)t.bindFramebuffer(i.FRAMEBUFFER,ve.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+Me,i.RENDERBUFFER,null),t.bindFramebuffer(i.FRAMEBUFFER,ve.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+Me,i.TEXTURE_2D,null,0);t.bindFramebuffer(i.READ_FRAMEBUFFER,ve.__webglMultisampledFramebuffer),A.texture.mipmaps.length>0?t.bindFramebuffer(i.DRAW_FRAMEBUFFER,ve.__webglFramebuffer[0]):t.bindFramebuffer(i.DRAW_FRAMEBUFFER,ve.__webglFramebuffer);for(let Me=0;Me<M.length;Me++){if(A.resolveDepthBuffer&&(A.depthBuffer&&(ae|=i.DEPTH_BUFFER_BIT),A.stencilBuffer&&A.resolveStencilBuffer&&(ae|=i.STENCIL_BUFFER_BIT)),ee){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,ve.__webglColorRenderbuffer[Me]);let Oe=n.get(M[Me]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,Oe,0)}i.blitFramebuffer(0,0,X,ue,0,0,X,ue,ae,i.NEAREST),l===!0&&(De.length=0,De.push(i.COLOR_ATTACHMENT0+Me),A.depthBuffer&&A.storeMultisampledDepthBuffer===!1&&De.push(oe),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,De))}if(t.bindFramebuffer(i.READ_FRAMEBUFFER,null),t.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),ee)for(let Me=0;Me<M.length;Me++){t.bindFramebuffer(i.FRAMEBUFFER,ve.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+Me,i.RENDERBUFFER,ve.__webglColorRenderbuffer[Me]);let Oe=n.get(M[Me]).__webglTexture;t.bindFramebuffer(i.FRAMEBUFFER,ve.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+Me,i.TEXTURE_2D,Oe,0)}t.bindFramebuffer(i.DRAW_FRAMEBUFFER,ve.__webglMultisampledFramebuffer)}else if(A.depthBuffer&&A.storeMultisampledDepthBuffer===!1&&l){let M=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[M])}}}function we(A){return Math.min(s.maxSamples,A.samples)}function le(A){let M=n.get(A);return A.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&M.__useRenderToTexture!==!1}function at(A){let M=a.render.frame;h.get(A)!==M&&(h.set(A,M),A.update())}function Ue(A,M){let X=A.colorSpace,ue=A.format,ae=A.type;return A.isCompressedTexture===!0||A.isVideoTexture===!0||X!==Ks&&X!==oi&&(_t.getTransfer(X)===wt?(ue!==Pn||ae!==cn)&&Je("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):et("WebGLTextures: Unsupported texture color space:",X)),M}function He(A){return typeof HTMLImageElement<"u"&&A instanceof HTMLImageElement?(c.width=A.naturalWidth||A.width,c.height=A.naturalHeight||A.height):typeof VideoFrame<"u"&&A instanceof VideoFrame?(c.width=A.displayWidth,c.height=A.displayHeight):(c.width=A.width,c.height=A.height),c}this.allocateTextureUnit=W,this.resetTextureUnits=Q,this.getTextureUnits=k,this.setTextureUnits=he,this.setTexture2D=ne,this.setTexture2DArray=de,this.setTexture3D=ce,this.setTextureCube=se,this.rebindTextures=gt,this.setupRenderTarget=lt,this.updateRenderTargetMipmap=C,this.updateMultisampleRenderTarget=Te,this.setupDepthRenderbuffer=vt,this.setupFrameBufferTexture=Ze,this.useMultisampledRTT=le,this.dispose=V}function Pm(i,e){function t(n,s=oi){let r,a=_t.getTransfer(s);if(n===cn)return i.UNSIGNED_BYTE;if(n===Eo)return i.UNSIGNED_SHORT_4_4_4_4;if(n===To)return i.UNSIGNED_SHORT_5_5_5_1;if(n===Ac)return i.UNSIGNED_INT_5_9_9_9_REV;if(n===Rc)return i.UNSIGNED_INT_10F_11F_11F_REV;if(n===Tc)return i.BYTE;if(n===wc)return i.SHORT;if(n===bs)return i.UNSIGNED_SHORT;if(n===bo)return i.INT;if(n===Cn)return i.UNSIGNED_INT;if(n===mn)return i.FLOAT;if(n===qt)return i.HALF_FLOAT;if(n===Cc)return i.ALPHA;if(n===Pc)return i.RGB;if(n===Pn)return i.RGBA;if(n===Hn)return i.DEPTH_COMPONENT;if(n===qn)return i.DEPTH_STENCIL;if(n===wo)return i.RED;if(n===Ao)return i.RED_INTEGER;if(n===Si)return i.RG;if(n===Ro)return i.RG_INTEGER;if(n===Co)return i.RGBA_INTEGER;if(n===Br||n===Hr||n===zr||n===kr)if(a===wt)if(r=e.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===Br)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===Hr)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===zr)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===kr)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=e.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===Br)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===Hr)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===zr)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===kr)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===Po||n===Io||n===Lo||n===No)if(r=e.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===Po)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===Io)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===Lo)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===No)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===Do||n===Uo||n===Oo||n===Fo||n===Bo||n===Gr||n===Ho)if(r=e.get("WEBGL_compressed_texture_etc"),r!==null){if(n===Do||n===Uo)return a===wt?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===Oo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(n===Fo)return r.COMPRESSED_R11_EAC;if(n===Bo)return r.COMPRESSED_SIGNED_R11_EAC;if(n===Gr)return r.COMPRESSED_RG11_EAC;if(n===Ho)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===zo||n===ko||n===Go||n===Vo||n===Wo||n===Xo||n===Yo||n===qo||n===$o||n===Zo||n===Ko||n===Jo||n===Qo||n===jo)if(r=e.get("WEBGL_compressed_texture_astc"),r!==null){if(n===zo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===ko)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===Go)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===Vo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===Wo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===Xo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===Yo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===qo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===$o)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===Zo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===Ko)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===Jo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===Qo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===jo)return a===wt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===el||n===tl||n===nl)if(r=e.get("EXT_texture_compression_bptc"),r!==null){if(n===el)return a===wt?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===tl)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===nl)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===il||n===sl||n===Vr||n===rl)if(r=e.get("EXT_texture_compression_rgtc"),r!==null){if(n===il)return r.COMPRESSED_RED_RGTC1_EXT;if(n===sl)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===Vr)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===rl)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===Wi?i.UNSIGNED_INT_24_8:i[n]!==void 0?i[n]:null}return{convert:t}}var Im=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,Lm=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,Qc=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(e,t){if(this.texture===null){let n=new ur(e.texture);(e.depthNear!==t.depthNear||e.depthFar!==t.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=n}}getMesh(e){if(this.texture!==null&&this.mesh===null){let t=e.cameras[0].viewport,n=new Bt({vertexShader:Im,fragmentShader:Lm,uniforms:{depthColor:{value:this.texture},depthWidth:{value:t.z},depthHeight:{value:t.w}}});this.mesh=new be(new Pt(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},jc=class extends zn{constructor(e,t){super();let n=this,s=null,r=1,a=null,o="local-floor",l=1,c=null,h=null,d=null,u=null,f=null,m=null,_=typeof XRWebGLBinding<"u",p=new Qc,g={},y=t.getContextAttributes(),S=null,v=null,w=[],T=[],x=new Ee,E=null,I=null,R=new nn;R.viewport=new Dt;let L=new nn;L.viewport=new Dt;let D=[R,L],U=new vo,B=null,V=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(H){let ne=w[H];return ne===void 0&&(ne=new ps,w[H]=ne),ne.getTargetRaySpace()},this.getControllerGrip=function(H){let ne=w[H];return ne===void 0&&(ne=new ps,w[H]=ne),ne.getGripSpace()},this.getHand=function(H){let ne=w[H];return ne===void 0&&(ne=new ps,w[H]=ne),ne.getHandSpace()};function J(H){let ne=T.indexOf(H.inputSource);if(ne===-1)return;let de=w[ne];de!==void 0&&(de.update(H.inputSource,H.frame,c||a),de.dispatchEvent({type:H.type,data:H.inputSource}))}function G(){s.removeEventListener("select",J),s.removeEventListener("selectstart",J),s.removeEventListener("selectend",J),s.removeEventListener("squeeze",J),s.removeEventListener("squeezestart",J),s.removeEventListener("squeezeend",J),s.removeEventListener("end",G),s.removeEventListener("inputsourceschange",z);for(let H=0;H<w.length;H++){let ne=T[H];ne!==null&&(T[H]=null,w[H].disconnect(ne))}B=null,V=null,p.reset();for(let H in g)delete g[H];if(e.setRenderTarget(S),f=null,u=null,d=null,s=null,v=null,W.stop(),n.isPresenting=!1,e.setPixelRatio(E),e.setSize(x.width,x.height,!1),I!==null){let H=I.camera;H.fov=I.fov,H.zoom=I.zoom,H.updateProjectionMatrix(),I=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(H){r=H,n.isPresenting===!0&&Je("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(H){o=H,n.isPresenting===!0&&Je("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return c||a},this.setReferenceSpace=function(H){c=H},this.getBaseLayer=function(){return u!==null?u:f},this.getBinding=function(){return d===null&&_&&(d=new XRWebGLBinding(s,t)),d},this.getFrame=function(){return m},this.getSession=function(){return s},this.setSession=async function(H){if(s=H,s!==null){if(S=e.getRenderTarget(),s.addEventListener("select",J),s.addEventListener("selectstart",J),s.addEventListener("selectend",J),s.addEventListener("squeeze",J),s.addEventListener("squeezestart",J),s.addEventListener("squeezeend",J),s.addEventListener("end",G),s.addEventListener("inputsourceschange",z),y.xrCompatible!==!0&&await t.makeXRCompatible(),E=e.getPixelRatio(),e.getSize(x),_&&"createProjectionLayer"in XRWebGLBinding.prototype){let de=null,ce=null,se=null;y.depth&&(se=y.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,de=y.stencil?qn:Hn,ce=y.stencil?Wi:Cn);let Se={colorFormat:t.RGBA8,depthFormat:se,scaleFactor:r};d=this.getBinding(),u=d.createProjectionLayer(Se),s.updateRenderState({layers:[u]}),e.setPixelRatio(1),e.setSize(u.textureWidth,u.textureHeight,!1),v=new Gt(u.textureWidth,u.textureHeight,{format:Pn,type:cn,depthTexture:new ii(u.textureWidth,u.textureHeight,ce,void 0,void 0,void 0,void 0,void 0,void 0,de),stencilBuffer:y.stencil,colorSpace:e.outputColorSpace,samples:y.antialias?4:0,resolveDepthBuffer:u.ignoreDepthValues===!1,resolveStencilBuffer:u.ignoreDepthValues===!1,storeMultisampledDepthBuffer:u.ignoreDepthValues===!1,storeMultisampledStencilBuffer:u.ignoreDepthValues===!1})}else{let de={antialias:y.antialias,alpha:!0,depth:y.depth,stencil:y.stencil,framebufferScaleFactor:r};f=new XRWebGLLayer(s,t,de),s.updateRenderState({baseLayer:f}),e.setPixelRatio(1),e.setSize(f.framebufferWidth,f.framebufferHeight,!1),v=new Gt(f.framebufferWidth,f.framebufferHeight,{format:Pn,type:cn,colorSpace:e.outputColorSpace,stencilBuffer:y.stencil,resolveDepthBuffer:f.ignoreDepthValues===!1,resolveStencilBuffer:f.ignoreDepthValues===!1,storeMultisampledDepthBuffer:f.ignoreDepthValues===!1,storeMultisampledStencilBuffer:f.ignoreDepthValues===!1})}v.isXRRenderTarget=!0,this.setFoveation(l),c=null,a=await s.requestReferenceSpace(o),W.setContext(s),W.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(s!==null)return s.environmentBlendMode},this.getDepthTexture=function(){return p.getDepthTexture()};function z(H){for(let ne=0;ne<H.removed.length;ne++){let de=H.removed[ne],ce=T.indexOf(de);ce>=0&&(T[ce]=null,w[ce].disconnect(de))}for(let ne=0;ne<H.added.length;ne++){let de=H.added[ne],ce=T.indexOf(de);if(ce===-1){for(let Se=0;Se<w.length;Se++)if(Se>=T.length){T.push(de),ce=Se;break}else if(T[Se]===null){T[Se]=de,ce=Se;break}if(ce===-1)break}let se=w[ce];se&&se.connect(de)}}function q(H,ne){ne===null?H.matrixWorld.copy(H.matrix):H.matrixWorld.multiplyMatrices(ne.matrixWorld,H.matrix),H.matrixWorldInverse.copy(H.matrixWorld).invert()}this.updateCamera=function(H){if(s===null)return;let ne=H.near,de=H.far;p.texture!==null&&(p.depthNear>0&&(ne=p.depthNear),p.depthFar>0&&(de=p.depthFar)),U.near=L.near=R.near=ne,U.far=L.far=R.far=de,(B!==U.near||V!==U.far)&&(s.updateRenderState({depthNear:U.near,depthFar:U.far}),B=U.near,V=U.far),U.layers.mask=H.layers.mask|6,R.layers.mask=U.layers.mask&-5,L.layers.mask=U.layers.mask&-3;let ce=H.parent,se=U.cameras;q(U,ce);for(let Se=0;Se<se.length;Se++)q(se[Se],ce);U.projectionMatrix.copy(R.projectionMatrix),U.projectionMatrixInverse.copy(R.projectionMatrixInverse),I===null&&H.isPerspectiveCamera&&(I={camera:H,fov:H.fov,zoom:H.zoom}),Q(H,U,ce)};function Q(H,ne,de){de===null?H.matrix.copy(ne.matrixWorld):(H.matrix.copy(de.matrixWorld),H.matrix.invert(),H.matrix.multiply(ne.matrixWorld)),H.matrix.decompose(H.position,H.quaternion,H.scale),H.updateMatrixWorld(!0),H.projectionMatrix.copy(ne.projectionMatrix),H.projectionMatrixInverse.copy(ne.projectionMatrixInverse),H.isPerspectiveCamera&&(H.fov=Xa*2*Math.atan(1/H.projectionMatrix.elements[5]),H.zoom=1)}this.getCamera=function(){return U},this.getFoveation=function(){if(!(u===null&&f===null))return l},this.setFoveation=function(H){l=H,u!==null&&(u.fixedFoveation=H),f!==null&&f.fixedFoveation!==void 0&&(f.fixedFoveation=H)},this.hasDepthSensing=function(){return p.texture!==null},this.getDepthSensingMesh=function(){return p.getMesh(U)},this.getCameraTexture=function(H){return g[H]};let k=null;function he(H,ne){if(h=ne.getViewerPose(c||a),m=ne,h!==null){let de=h.views;f!==null&&(e.setRenderTargetFramebuffer(v,f.framebuffer),e.setRenderTarget(v));let ce=!1;de.length!==U.cameras.length&&(U.cameras.length=0,ce=!0);for(let _e=0;_e<de.length;_e++){let Ve=de[_e],Ye=null;if(f!==null)Ye=f.getViewport(Ve);else{let ze=d.getViewSubImage(u,Ve);Ye=ze.viewport,_e===0&&(e.setRenderTargetTextures(v,ze.colorTexture,ze.depthStencilTexture),e.setRenderTarget(v))}let ge=D[_e];ge===void 0&&(ge=new nn,ge.layers.enable(_e),ge.viewport=new Dt,D[_e]=ge),ge.matrix.fromArray(Ve.transform.matrix),ge.matrix.decompose(ge.position,ge.quaternion,ge.scale),ge.projectionMatrix.fromArray(Ve.projectionMatrix),ge.projectionMatrixInverse.copy(ge.projectionMatrix).invert(),ge.viewport.set(Ye.x,Ye.y,Ye.width,Ye.height),_e===0&&(U.matrix.copy(ge.matrix),U.matrix.decompose(U.position,U.quaternion,U.scale)),ce===!0&&U.cameras.push(ge)}let se=s.enabledFeatures;if(se&&se.includes("depth-sensing")&&s.depthUsage=="gpu-optimized"&&_){d=n.getBinding();let _e=d.getDepthInformation(de[0]);_e&&_e.isValid&&_e.texture&&p.init(_e,s.renderState)}if(se&&se.includes("camera-access")&&_){e.state.unbindTexture(),d=n.getBinding();for(let _e=0;_e<de.length;_e++){let Ve=de[_e].camera;if(Ve){let Ye=g[Ve];Ye||(Ye=new ur,g[Ve]=Ye);let ge=d.getCameraImage(Ve);Ye.sourceTexture=ge}}}}for(let de=0;de<w.length;de++){let ce=T[de],se=w[de];ce!==null&&se!==void 0&&se.update(ce,ne,c||a)}k&&k(H,ne),ne.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:ne}),m=null}let W=new c0;W.setAnimationLoop(he),this.setAnimationLoop=function(H){k=H},this.dispose=function(){}}},Nm=new At,y0=new rt;y0.set(-1,0,0,0,1,0,0,0,1);function Dm(i,e){function t(p,g){p.matrixAutoUpdate===!0&&p.updateMatrix(),g.value.copy(p.matrix)}function n(p,g){g.color.getRGB(p.fogColor.value,Hc(i)),g.isFog?(p.fogNear.value=g.near,p.fogFar.value=g.far):g.isFogExp2&&(p.fogDensity.value=g.density)}function s(p,g,y,S,v){g.isNodeMaterial?g.uniformsNeedUpdate=!1:g.isMeshBasicMaterial?r(p,g):g.isMeshLambertMaterial?(r(p,g),g.envMap&&(p.envMapIntensity.value=g.envMapIntensity)):g.isMeshToonMaterial?(r(p,g),d(p,g)):g.isMeshPhongMaterial?(r(p,g),h(p,g),g.envMap&&(p.envMapIntensity.value=g.envMapIntensity)):g.isMeshStandardMaterial?(r(p,g),u(p,g),g.isMeshPhysicalMaterial&&f(p,g,v)):g.isMeshMatcapMaterial?(r(p,g),m(p,g)):g.isMeshDepthMaterial?r(p,g):g.isMeshDistanceMaterial?(r(p,g),_(p,g)):g.isMeshNormalMaterial?r(p,g):g.isLineBasicMaterial?(a(p,g),g.isLineDashedMaterial&&o(p,g)):g.isPointsMaterial?l(p,g,y,S):g.isSpriteMaterial?c(p,g):g.isShadowMaterial?(p.color.value.copy(g.color),p.opacity.value=g.opacity):g.isShaderMaterial&&(g.uniformsNeedUpdate=!1)}function r(p,g){p.opacity.value=g.opacity,g.color&&p.diffuse.value.copy(g.color),g.emissive&&p.emissive.value.copy(g.emissive).multiplyScalar(g.emissiveIntensity),g.map&&(p.map.value=g.map,t(g.map,p.mapTransform)),g.alphaMap&&(p.alphaMap.value=g.alphaMap,t(g.alphaMap,p.alphaMapTransform)),g.bumpMap&&(p.bumpMap.value=g.bumpMap,t(g.bumpMap,p.bumpMapTransform),p.bumpScale.value=g.bumpScale,g.side===jt&&(p.bumpScale.value*=-1)),g.normalMap&&(p.normalMap.value=g.normalMap,t(g.normalMap,p.normalMapTransform),p.normalScale.value.copy(g.normalScale),g.side===jt&&p.normalScale.value.negate()),g.displacementMap&&(p.displacementMap.value=g.displacementMap,t(g.displacementMap,p.displacementMapTransform),p.displacementScale.value=g.displacementScale,p.displacementBias.value=g.displacementBias),g.emissiveMap&&(p.emissiveMap.value=g.emissiveMap,t(g.emissiveMap,p.emissiveMapTransform)),g.specularMap&&(p.specularMap.value=g.specularMap,t(g.specularMap,p.specularMapTransform)),g.alphaTest>0&&(p.alphaTest.value=g.alphaTest);let y=e.get(g),S=y.envMap,v=y.envMapRotation;S&&(p.envMap.value=S,p.envMapRotation.value.setFromMatrix4(Nm.makeRotationFromEuler(v)).transpose(),S.isCubeTexture&&S.isRenderTargetTexture===!1&&p.envMapRotation.value.premultiply(y0),p.reflectivity.value=g.reflectivity,p.ior.value=g.ior,p.refractionRatio.value=g.refractionRatio),g.lightMap&&(p.lightMap.value=g.lightMap,p.lightMapIntensity.value=g.lightMapIntensity,t(g.lightMap,p.lightMapTransform)),g.aoMap&&(p.aoMap.value=g.aoMap,p.aoMapIntensity.value=g.aoMapIntensity,t(g.aoMap,p.aoMapTransform))}function a(p,g){p.diffuse.value.copy(g.color),p.opacity.value=g.opacity,g.map&&(p.map.value=g.map,t(g.map,p.mapTransform))}function o(p,g){p.dashSize.value=g.dashSize,p.totalSize.value=g.dashSize+g.gapSize,p.scale.value=g.scale}function l(p,g,y,S){p.diffuse.value.copy(g.color),p.opacity.value=g.opacity,p.size.value=g.size*y,p.scale.value=S*.5,g.map&&(p.map.value=g.map,t(g.map,p.uvTransform)),g.alphaMap&&(p.alphaMap.value=g.alphaMap,t(g.alphaMap,p.alphaMapTransform)),g.alphaTest>0&&(p.alphaTest.value=g.alphaTest)}function c(p,g){p.diffuse.value.copy(g.color),p.opacity.value=g.opacity,p.rotation.value=g.rotation,g.map&&(p.map.value=g.map,t(g.map,p.mapTransform)),g.alphaMap&&(p.alphaMap.value=g.alphaMap,t(g.alphaMap,p.alphaMapTransform)),g.alphaTest>0&&(p.alphaTest.value=g.alphaTest)}function h(p,g){p.specular.value.copy(g.specular),p.shininess.value=Math.max(g.shininess,1e-4)}function d(p,g){g.gradientMap&&(p.gradientMap.value=g.gradientMap)}function u(p,g){p.metalness.value=g.metalness,g.metalnessMap&&(p.metalnessMap.value=g.metalnessMap,t(g.metalnessMap,p.metalnessMapTransform)),p.roughness.value=g.roughness,g.roughnessMap&&(p.roughnessMap.value=g.roughnessMap,t(g.roughnessMap,p.roughnessMapTransform)),g.envMap&&(p.envMapIntensity.value=g.envMapIntensity)}function f(p,g,y){p.ior.value=g.ior,g.diffuseRoughness>0&&(p.diffuseRoughness.value=g.diffuseRoughness,g.diffuseRoughnessMap&&(p.diffuseRoughnessMap.value=g.diffuseRoughnessMap,t(g.diffuseRoughnessMap,p.diffuseRoughnessMapTransform))),g.sheen>0&&(p.sheenColor.value.copy(g.sheenColor).multiplyScalar(g.sheen),p.sheenRoughness.value=g.sheenRoughness,g.sheenColorMap&&(p.sheenColorMap.value=g.sheenColorMap,t(g.sheenColorMap,p.sheenColorMapTransform)),g.sheenRoughnessMap&&(p.sheenRoughnessMap.value=g.sheenRoughnessMap,t(g.sheenRoughnessMap,p.sheenRoughnessMapTransform))),g.clearcoat>0&&(p.clearcoat.value=g.clearcoat,p.clearcoatRoughness.value=g.clearcoatRoughness,g.clearcoatMap&&(p.clearcoatMap.value=g.clearcoatMap,t(g.clearcoatMap,p.clearcoatMapTransform)),g.clearcoatRoughnessMap&&(p.clearcoatRoughnessMap.value=g.clearcoatRoughnessMap,t(g.clearcoatRoughnessMap,p.clearcoatRoughnessMapTransform)),g.clearcoatNormalMap&&(p.clearcoatNormalMap.value=g.clearcoatNormalMap,t(g.clearcoatNormalMap,p.clearcoatNormalMapTransform),p.clearcoatNormalScale.value.copy(g.clearcoatNormalScale),g.side===jt&&p.clearcoatNormalScale.value.negate())),g.dispersion>0&&(p.dispersion.value=g.dispersion),g.retroreflectivity>0&&(p.retroreflectivity.value=g.retroreflectivity),g.iridescence>0&&(p.iridescence.value=g.iridescence,p.iridescenceIOR.value=g.iridescenceIOR,p.iridescenceThicknessMinimum.value=g.iridescenceThicknessMinimum,p.iridescenceThicknessMaximum.value=g.iridescenceThicknessMaximum,g.iridescenceMap&&(p.iridescenceMap.value=g.iridescenceMap,t(g.iridescenceMap,p.iridescenceMapTransform)),g.iridescenceThicknessMap&&(p.iridescenceThicknessMap.value=g.iridescenceThicknessMap,t(g.iridescenceThicknessMap,p.iridescenceThicknessMapTransform))),g.transmission>0&&(p.transmission.value=g.transmission,p.transmissionSamplerMap.value=y.texture,p.transmissionSamplerSize.value.set(y.width,y.height),g.transmissionMap&&(p.transmissionMap.value=g.transmissionMap,t(g.transmissionMap,p.transmissionMapTransform)),p.thickness.value=g.thickness,g.thicknessMap&&(p.thicknessMap.value=g.thicknessMap,t(g.thicknessMap,p.thicknessMapTransform)),p.attenuationDistance.value=g.attenuationDistance,p.attenuationColor.value.copy(g.attenuationColor)),g.anisotropy>0&&(p.anisotropyVector.value.set(g.anisotropy*Math.cos(g.anisotropyRotation),g.anisotropy*Math.sin(g.anisotropyRotation)),g.anisotropyMap&&(p.anisotropyMap.value=g.anisotropyMap,t(g.anisotropyMap,p.anisotropyMapTransform))),p.specularIntensity.value=g.specularIntensity,p.specularColor.value.copy(g.specularColor),g.specularColorMap&&(p.specularColorMap.value=g.specularColorMap,t(g.specularColorMap,p.specularColorMapTransform)),g.specularIntensityMap&&(p.specularIntensityMap.value=g.specularIntensityMap,t(g.specularIntensityMap,p.specularIntensityMapTransform))}function m(p,g){g.matcap&&(p.matcap.value=g.matcap)}function _(p,g){let y=e.get(g).light;p.referencePosition.value.setFromMatrixPosition(y.matrixWorld),p.nearDistance.value=y.shadow.camera.near,p.farDistance.value=y.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:s}}function Um(i,e,t,n){let s={},r={};function a(y,S){let v=S.program;n.uniformBlockBinding(y,v,s[y.id])}function o(y,S){let v=s[y.id];v===void 0&&(m(y),v=l(y),s[y.id]=v,y.addEventListener("dispose",p));let w=S.program;n.updateUBOMapping(y,w);let T=e.render.frame;r[y.id]!==T&&(c(y),r[y.id]=T)}function l(y){let S=i.createBuffer(),v=y.__size,w=y.usage;return i.bindBuffer(i.UNIFORM_BUFFER,S),i.bufferData(i.UNIFORM_BUFFER,v,w),i.bindBuffer(i.UNIFORM_BUFFER,null),S}function c(y){let S=s[y.id],v=y.uniforms,w=y.__cache;i.bindBuffer(i.UNIFORM_BUFFER,S);for(let T=0,x=v.length;T<x;T++){let E=v[T];if(Array.isArray(E))for(let I=0,R=E.length;I<R;I++)h(E[I],T,I,w);else h(E,T,0,w)}i.bindBuffer(i.UNIFORM_BUFFER,null)}function h(y,S,v,w){if(u(y,S,v,w)===!0){let T=y.__offset,x=y.value;if(Array.isArray(x)){let E=0;for(let I=0;I<x.length;I++){let R=x[I],L=_(R,!0);d(R,y.__data,E),E+=L.storage/Float32Array.BYTES_PER_ELEMENT}}else d(x,y.__data,0);i.bufferSubData(i.UNIFORM_BUFFER,T,y.__data)}}function d(y,S,v){typeof y=="number"||typeof y=="boolean"?S[v]=y:y.isMatrix3?(S[v]=y.elements[0],S[v+1]=y.elements[1],S[v+2]=y.elements[2],S[v+3]=0,S[v+4]=y.elements[3],S[v+5]=y.elements[4],S[v+6]=y.elements[5],S[v+7]=0,S[v+8]=y.elements[6],S[v+9]=y.elements[7],S[v+10]=y.elements[8],S[v+11]=0):ArrayBuffer.isView(y)?S.set(y.subarray(0,S.length-v),v):y.toArray(S,v)}function u(y,S,v,w){let T=y.value,x=S+"_"+v;if(Array.isArray(T)){w[x]===void 0&&(w[x]=[]);let E=w[x],I=!1;for(let R=0;R<T.length;R++)f(T[R],E,R)===!0&&(I=!0);return I}return f(T,w,x)}function f(y,S,v){if(S[v]===void 0)return typeof y=="number"||typeof y=="boolean"?S[v]=y:ArrayBuffer.isView(y)?S[v]=y.slice():S[v]=y.clone(),!0;{let w=S[v];if(typeof y=="number"||typeof y=="boolean"){if(w!==y)return S[v]=y,!0}else{if(ArrayBuffer.isView(y))return!0;if(w.equals(y)===!1)return w.copy(y),!0}}return!1}function m(y){let S=y.uniforms,v=0,w=16;for(let x=0,E=S.length;x<E;x++){let I=Array.isArray(S[x])?S[x]:[S[x]];for(let R=0,L=I.length;R<L;R++){let D=I[R],U=Array.isArray(D.value)?D.value:[D.value],B=Array.isArray(S[x])||Array.isArray(D.value),V=v;for(let G=0,z=U.length;G<z;G++){let q=U[G],Q=_(q,B),k=v%w,he=k%Q.boundary,W=k+he;v+=he,W!==0&&w-W<Q.storage&&(v+=w-W),G===0&&(V=v),v+=Q.storage}let J=D.type==="int"?Int32Array:D.type==="uint"?Uint32Array:Float32Array;D.__data=new J((v-V)/Float32Array.BYTES_PER_ELEMENT),D.__offset=V}}let T=v%w;return T>0&&(v+=w-T),y.__size=v,y.__cache={},this}function _(y,S){let v={boundary:0,storage:0};return typeof y=="number"||typeof y=="boolean"?(v.boundary=4,v.storage=4):y.isVector2?(v.boundary=8,v.storage=8):y.isVector3||y.isColor?(v.boundary=16,v.storage=12):y.isVector4?(v.boundary=16,v.storage=16):y.isMatrix3?(v.boundary=16,v.storage=48):y.isMatrix4?(v.boundary=16,v.storage=64):y.isTexture?Je("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(y)?(v.boundary=16,v.storage=y.byteLength):Je("WebGLRenderer: Unsupported uniform value type.",y),S===!0&&(v.boundary=16,v.storage=Math.ceil(v.storage/16)*16),v}function p(y){let S=y.target;S.removeEventListener("dispose",p),i.deleteBuffer(s[S.id]),delete s[S.id],delete r[S.id]}function g(){for(let y in s)i.deleteBuffer(s[y]);s={},r={}}return{bind:a,update:o,dispose:g}}var Om=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),$n=null;function Fm(){return $n===null&&($n=new ar(Om,16,16,Si,qt),$n.name="DFG_LUT",$n.minFilter=Qt,$n.magFilter=Qt,$n.wrapS=dn,$n.wrapT=dn,$n.generateMipmaps=!1,$n.needsUpdate=!0),$n}var dl=class{constructor(e={}){let{canvas:t=Iu(),context:n=null,depth:s=!0,stencil:r=!1,alpha:a=!1,antialias:o=!1,premultipliedAlpha:l=!0,preserveDrawingBuffer:c=!1,powerPreference:h="default",failIfMajorPerformanceCaveat:d=!1,reversedDepthBuffer:u=!1,outputBufferType:f=cn}=e;this.isWebGLRenderer=!0;let m;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");m=n.getContextAttributes().alpha}else m=a;let _=f,p=new Set([Co,Ro,Ao]),g=new Set([cn,Cn,bs,Wi,Eo,To]),y=new Uint32Array(4),S=new Int32Array(4),v={textures:[],min:[],max:[],resolution:[],intensity:[]},w=null,T=null,x=[],E=[],I=null;this.domElement=t,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=Yn,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let R=this,L=!1,D=null,U=null,B=null,V=null;this._outputColorSpace=yt;let J=0,G=0,z=null,q=-1,Q=null,k=new Dt,he=new Dt,W=null,H=new ie(0),ne=0,de=t.width,ce=t.height,se=1,Se=null,qe=null,_e=new Dt(0,0,de,ce),Ve=new Dt(0,0,de,ce),Ye=!1,ge=new mi,ze=new Za,Xe=!1,Qe=!1,Ze=new At,ht=new O,pt=new Dt,vt={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},gt=!1;function lt(){return z===null?se:1}let C=n;function De(b,F){return t.getContext(b,F)}let Te,we,le,at,Ue,He,A,M,X,ue,ae,oe,ve,ee,te,Me,Oe,N,Z,fe,ye,Re,Pe;try{let b={alpha:!0,depth:s,stencil:r,antialias:o,premultipliedAlpha:l,preserveDrawingBuffer:c,powerPreference:h,failIfMajorPerformanceCaveat:d};if("setAttribute"in t&&t.setAttribute("data-engine",`three.js r${"188"}`),t.addEventListener("webglcontextlost",nt,!1),t.addEventListener("webglcontextrestored",Be,!1),t.addEventListener("webglcontextcreationerror",Ie,!1),C===null){let F="webgl2";if(C=De(F,b),C===null)throw De(F)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}We()}catch(b){throw t.removeEventListener("webglcontextlost",nt,!1),t.removeEventListener("webglcontextrestored",Be,!1),t.removeEventListener("webglcontextcreationerror",Ie,!1),et("WebGLRenderer: "+b.message),b}function We(){Te=new $p(C),Te.init(),ye=new Pm(C,Te),we=new Fp(C,Te,e,ye),le=new Rm(C,Te),we.reversedDepthBuffer&&u&&le.buffers.depth.setReversed(!0),U=C.createFramebuffer(),B=C.createFramebuffer(),V=C.createFramebuffer(),at=new Jp(C),Ue=new pm,He=new Cm(C,Te,le,Ue,we,ye,at),A=new qp(R),M=new Zd(C),Re=new Up(C,M),X=new Zp(C,M,at,Re),ue=new jp(C,X,M,Re,at),N=new Qp(C,we,He),te=new Bp(Ue),ae=new fm(R,A,Te,we,Re,te),oe=new Dm(R,Ue),ve=new gm,ee=new Sm(Te),Oe=new Dp(R,A,le,ue,m,l),Me=new Am(R,ue,we),Pe=new Um(C,at,we,le),Z=new Op(C,Te,at),fe=new Kp(C,Te,at),at.programs=ae.programs,R.capabilities=we,R.extensions=Te,R.properties=Ue,R.renderLists=ve,R.shadowMap=Me,R.state=le,R.info=at}_!==cn&&(I=new t2(_,t.width,t.height,o,s,r));let pe=new jc(R,C);this.xr=pe,this.getContext=function(){return C},this.getContextAttributes=function(){return C.getContextAttributes()},this.forceContextLoss=function(){let b=Te.get("WEBGL_lose_context");b&&b.loseContext()},this.forceContextRestore=function(){let b=Te.get("WEBGL_lose_context");b&&b.restoreContext()},this.getPixelRatio=function(){return se},this.setPixelRatio=function(b){b===void 0||b===se||(se=b,this.setSize(de,ce,!1))},this.getSize=function(b){return b.set(de,ce)},this.setSize=function(b,F,j=!0){if(pe.isPresenting){Je("WebGLRenderer: Can't change size while VR device is presenting.");return}de=b,ce=F,t.width=Math.floor(b*se),t.height=Math.floor(F*se),j===!0&&(t.style.width=b+"px",t.style.height=F+"px"),I!==null&&I.setSize(t.width,t.height),this.setViewport(0,0,b,F)},this.getDrawingBufferSize=function(b){return b.set(de*se,ce*se).floor()},this.setDrawingBufferSize=function(b,F,j){de=b,ce=F,se=j,t.width=Math.floor(b*j),t.height=Math.floor(F*j),I!==null&&I.setSize(t.width,t.height),this.setViewport(0,0,b,F)},this.setEffects=function(b){if(_===cn){et("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(b){for(let F=0;F<b.length;F++)if(b[F].isOutputPass===!0){Je("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}I.setEffects(b||[])},this.getCurrentViewport=function(b){return b.copy(k)},this.getViewport=function(b){return b.copy(_e)},this.setViewport=function(b,F,j,Y){b.isVector4?_e.set(b.x,b.y,b.z,b.w):_e.set(b,F,j,Y),le.viewport(k.copy(_e).multiplyScalar(lt()).round())},this.getScissor=function(b){return b.copy(Ve)},this.setScissor=function(b,F,j,Y){b.isVector4?Ve.set(b.x,b.y,b.z,b.w):Ve.set(b,F,j,Y),le.scissor(he.copy(Ve).multiplyScalar(lt()).round())},this.getScissorTest=function(){return Ye},this.setScissorTest=function(b){le.setScissorTest(Ye=b)},this.setOpaqueSort=function(b){Se=b},this.setTransparentSort=function(b){qe=b},this.getClearColor=function(b){return b.copy(Oe.getClearColor())},this.setClearColor=function(){Oe.setClearColor(...arguments)},this.getClearAlpha=function(){return Oe.getClearAlpha()},this.setClearAlpha=function(){Oe.setClearAlpha(...arguments)},this.clear=function(b=!0,F=!0,j=!0){let Y=0;if(b){let $=!1;if(z!==null){let Ae=z.texture.format;$=p.has(Ae)}if($){let Ae=z.texture.type,ke=g.has(Ae),P=Oe.getClearColor(),K=Oe.getClearAlpha(),re=P.r,me=P.g,xe=P.b;ke?(y[0]=re,y[1]=me,y[2]=xe,y[3]=K,C.clearBufferuiv(C.COLOR,0,y)):(S[0]=re,S[1]=me,S[2]=xe,S[3]=K,C.clearBufferiv(C.COLOR,0,S))}else Y|=C.COLOR_BUFFER_BIT}F&&(Y|=C.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),j&&(Y|=C.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),Y!==0&&C.clear(Y)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(b){b.setRenderer(this),D=b},this.dispose=function(){t.removeEventListener("webglcontextlost",nt,!1),t.removeEventListener("webglcontextrestored",Be,!1),t.removeEventListener("webglcontextcreationerror",Ie,!1),I!==null&&I.dispose(),Oe.dispose(),ve.dispose(),ee.dispose(),He.dispose(),Ue.dispose(),A.dispose(),ue.dispose(),X.dispose(),Re.dispose(),Pe.dispose(),ae.dispose(),pe.dispose(),pe.removeEventListener("sessionstart",Qr),pe.removeEventListener("sessionend",jr),Ln.stop()};function nt(b){b.preventDefault(),Oc("WebGLRenderer: Context Lost."),L=!0}function Be(){Oc("WebGLRenderer: Context Restored."),L=!1;let b=at.autoReset,F=Me.enabled,j=Me.autoUpdate,Y=Me.needsUpdate,$=Me.type;We(),at.autoReset=b,Me.enabled=F,Me.autoUpdate=j,Me.needsUpdate=Y,Me.type=$}function Ie(b){et("WebGLRenderer: A WebGL context could not be created. Reason: ",b.statusMessage)}function it(b){let F=b.target;F.removeEventListener("dispose",it),Ht(F)}function Ht(b){on(b),Ue.remove(b)}function on(b){let F=Ue.get(b).programs;F!==void 0&&(F.forEach(function(j){ae.releaseProgram(j)}),(b.isShaderMaterial||b.isNodeMaterial)&&ae.releaseShaderCache(b))}this.renderBufferDirect=function(b,F,j,Y,$,Ae){F===null&&(F=vt);let ke=$.isMesh&&$.matrixWorld.determinantAffine()<0,P=Cl(b,F,j,Y,$);le.setMaterial(Y,ke);let K=j.index,re=1;if(Y.wireframe===!0){if(K=X.getWireframeAttribute(j),K===void 0)return;re=2}let me=j.drawRange,xe=j.attributes.position,Ce=me.start*re,$e=(me.start+me.count)*re;Ae!==null&&(Ce=Math.max(Ce,Ae.start*re),$e=Math.min($e,(Ae.start+Ae.count)*re)),K!==null?(Ce=Math.max(Ce,0),$e=Math.min($e,K.count)):xe!=null&&(Ce=Math.max(Ce,0),$e=Math.min($e,xe.count));let st=$e-Ce;if(st<0||st===1/0)return;Re.setup($,Y,P,j,K);let tt,xt=Z;if(K!==null&&(tt=M.get(K),xt=fe,xt.setIndex(tt)),$.isMesh)Y.wireframe===!0?(le.setLineWidth(Y.wireframeLinewidth*lt()),xt.setMode(C.LINES)):xt.setMode(C.TRIANGLES);else if($.isLine){let Ut=Y.linewidth;Ut===void 0&&(Ut=1),le.setLineWidth(Ut*lt()),$.isLineSegments?xt.setMode(C.LINES):$.isLineLoop?xt.setMode(C.LINE_LOOP):xt.setMode(C.LINE_STRIP)}else $.isPoints?xt.setMode(C.POINTS):$.isSprite&&xt.setMode(C.TRIANGLES);if($.isBatchedMesh)if(Te.get("WEBGL_multi_draw"))xt.renderMultiDraw($._multiDrawStarts,$._multiDrawCounts,$._multiDrawCount);else{let Ut=$._multiDrawStarts,Fe=$._multiDrawCounts,Vt=$._multiDrawCount,Et=K?M.get(K).bytesPerElement:1,Un=Ue.get(Y).currentProgram.getUniforms();for(let Xt=0;Xt<Vt;Xt++)Un.setValue(C,"_gl_DrawID",Xt),xt.render(Ut[Xt]/Et,Fe[Xt])}else if($.isInstancedMesh)xt.renderInstances(Ce,st,$.count);else if(j.isInstancedBufferGeometry){let Ut=j._maxInstanceCount!==void 0?j._maxInstanceCount:1/0,Fe=Math.min(j.instanceCount,Ut);xt.renderInstances(Ce,st,Fe)}else xt.render(Ce,st)};function wi(b,F,j,Y){D!==null&&b.isNodeMaterial&&D.setObject(Y,b),Xe===!0&&te.setState(b,j,!1),b.transparent===!0&&b.side===ln&&b.forceSinglePass===!1?(b.side=jt,b.needsUpdate=!0,rn(b,F,Y),b.side=yi,b.needsUpdate=!0,rn(b,F,Y),b.side=ln):rn(b,F,Y)}this.compile=function(b,F,j=null){j===null&&(j=b),D!==null&&D.renderStart(b,F,j),T=ee.get(j),T.init(F),E.push(T),j.traverseVisible(function($){$.isLight&&$.layers.test(F.layers)&&(T.pushLight($),$.castShadow&&T.pushShadow($))}),b!==j&&b.traverseVisible(function($){$.isLight&&$.layers.test(F.layers)&&(T.pushLight($),$.castShadow&&T.pushShadow($))}),T.setupLights(),D!==null&&D.updateLights(T.state.lightsArray),Qe=this.localClippingEnabled,Xe=te.init(this.clippingPlanes,Qe),Xe===!0&&te.setGlobalState(this.clippingPlanes,F),D!==null&&Me.render(T.state.shadowsArray,j,F);let Y=new Set;return b.traverse(function($){if(!($.isMesh||$.isPoints||$.isLine||$.isSprite))return;let Ae=$.material;if(Ae)if(Array.isArray(Ae))for(let ke=0;ke<Ae.length;ke++){let P=Ae[ke];wi(P,j,F,$),Y.add(P)}else wi(Ae,j,F,$),Y.add(Ae)}),T=E.pop(),D!==null&&D.renderEnd(),Y},this.compileAsync=function(b,F,j=null){let Y=this.compile(b,F,j);return new Promise($=>{function Ae(){if(Y.forEach(function(ke){let K=Ue.get(ke).currentProgram;(K===void 0||K.isReady())&&Y.delete(ke)}),Y.size===0){$(b);return}setTimeout(Ae,10)}Te.get("KHR_parallel_shader_compile")!==null?Ae():setTimeout(Ae,10)})};let Ns=null;function Rl(b){Ns&&Ns(b)}function Qr(){Ln.stop()}function jr(){Ln.start()}let Ln=new c0;Ln.setAnimationLoop(Rl),typeof self<"u"&&Ln.setContext(self),this.setAnimationLoop=function(b){Ns=b,pe.setAnimationLoop(b),b===null?Ln.stop():Ln.start()},pe.addEventListener("sessionstart",Qr),pe.addEventListener("sessionend",jr),this.render=function(b,F){if(F!==void 0&&F.isCamera!==!0){et("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(L===!0)return;D!==null&&D.renderStart(b,F);let j=pe.enabled===!0&&pe.isPresenting===!0,Y=I!==null&&(z===null||j)&&I.begin(R,z);if(b.matrixWorldAutoUpdate===!0&&b.updateMatrixWorld(),F.parent===null&&F.matrixWorldAutoUpdate===!0&&F.updateMatrixWorld(),pe.enabled===!0&&pe.isPresenting===!0&&(I===null||I.isCompositing()===!1)&&(pe.cameraAutoUpdate===!0&&pe.updateCamera(F),F=pe.getCamera()),b.isScene===!0&&b.onBeforeRender(R,b,F,z),T=ee.get(b,E.length),T.init(F),T.state.textureUnits=He.getTextureUnits(),E.push(T),Ze.multiplyMatrices(F.projectionMatrix,F.matrixWorldInverse),F.isArrayCamera?ze.setFromArrayCamera(F):ge.setFromProjectionMatrix(Ze,_n,F.reversedDepth),Qe=this.localClippingEnabled,Xe=te.init(this.clippingPlanes,Qe),w=ve.get(b,x.length),w.init(),x.push(w),this.info.render.frame++,pe.enabled===!0&&pe.isPresenting===!0){let ke=R.xr.getDepthSensingMesh();ke!==null&&Ds(ke,F,-1/0,R.sortObjects)}Ds(b,F,0,R.sortObjects),w.finish(),D!==null&&D.updateLights(T.state.lightsArray),R.sortObjects===!0&&w.sort(Se,qe),gt=pe.enabled===!1||pe.isPresenting===!1||pe.hasDepthSensing()===!1,gt&&Oe.addToRenderList(w,b),this.info.autoReset===!0&&this.info.reset(),Xe===!0&&te.beginShadows();let $=T.state.shadowsArray;if(Me.render($,b,F),Xe===!0&&te.endShadows(),(Y&&I.hasRenderPass())===!1){let ke=w.opaque,P=w.transmissive;if(T.setupLights(),F.isArrayCamera){let K=F.cameras;if(P.length>0)for(let re=0,me=K.length;re<me;re++){let xe=K[re];Us(ke,P,b,xe)}gt&&Oe.render(b);for(let re=0,me=K.length;re<me;re++){let xe=K[re];Nn(w,b,xe,xe.viewport)}}else P.length>0&&Us(ke,P,b,F),gt&&Oe.render(b),Nn(w,b,F)}z!==null&&G===0&&(He.updateMultisampleRenderTarget(z),He.updateRenderTargetMipmap(z)),Y&&I.end(R),b.isScene===!0&&b.onAfterRender(R,b,F),Re.resetDefaultState(),q=-1,Q=null,E.pop(),E.length>0?(T=E[E.length-1],He.setTextureUnits(T.state.textureUnits),Xe===!0&&te.setGlobalState(R.clippingPlanes,T.state.camera)):T=null,x.pop(),x.length>0?w=x[x.length-1]:w=null,D!==null&&D.renderEnd()};function Ds(b,F,j,Y){if(b.visible===!1)return;if(b.layers.test(F.layers)){if(b.isGroup)j=b.renderOrder;else if(b.isLOD)b.autoUpdate===!0&&b.update(F);else if(b.isLight)T.pushLight(b),b.castShadow&&T.pushShadow(b);else if(b.isSprite){let ke=F.isArrayCamera?ze:ge;if(!b.frustumCulled||b.intersectsFrustum(ke)){Y&&pt.setFromMatrixPosition(b.matrixWorld).applyMatrix4(Ze);let P=ue.update(b),K=b.material;K.visible&&w.push(b,P,K,j,pt.z,null,F)}}else if(b.isMesh||b.isLine||b.isPoints){let ke=F.isArrayCamera?ze:ge;if(!b.frustumCulled||b.intersectsFrustum(ke)){let P=ue.update(b),K=b.material;if(Y&&(b.boundingSphere!==void 0?(b.boundingSphere===null&&b.computeBoundingSphere(),pt.copy(b.boundingSphere.center)):(P.boundingSphere===null&&P.computeBoundingSphere(),pt.copy(P.boundingSphere.center)),pt.applyMatrix4(b.matrixWorld).applyMatrix4(Ze)),Array.isArray(K)){let re=P.groups;for(let me=0,xe=re.length;me<xe;me++){let Ce=re[me],$e=K[Ce.materialIndex];$e&&$e.visible&&w.push(b,P,$e,j,pt.z,Ce,F)}}else K.visible&&w.push(b,P,K,j,pt.z,null,F)}}}let Ae=b.children;for(let ke=0,P=Ae.length;ke<P;ke++)Ds(Ae[ke],F,j,Y)}function Nn(b,F,j,Y){let{opaque:$,transmissive:Ae,transparent:ke}=b;T.setupLightsView(j),Xe===!0&&te.setGlobalState(R.clippingPlanes,j),Y&&le.viewport(k.copy(Y)),$.length>0&&Ai($,F,j),Ae.length>0&&Ai(Ae,F,j),ke.length>0&&Ai(ke,F,j),le.buffers.depth.setTest(!0),le.buffers.depth.setMask(!0),le.buffers.color.setMask(!0),le.setPolygonOffset(!1)}function Us(b,F,j,Y){if((j.isScene===!0?j.overrideMaterial:null)!==null)return;if(T.state.transmissionRenderTarget[Y.id]===void 0){let Ce=Te.has("EXT_color_buffer_half_float")||Te.has("EXT_color_buffer_float");T.state.transmissionRenderTarget[Y.id]=new Gt(1,1,{generateMipmaps:!0,type:Ce?qt:cn,minFilter:ai,samples:Math.max(4,we.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:_t.workingColorSpace})}let Ae=T.state.transmissionRenderTarget[Y.id],ke=Y.viewport||k;Ae.setSize(ke.z*R.transmissionResolutionScale,ke.w*R.transmissionResolutionScale);let P=R.getRenderTarget(),K=R.getActiveCubeFace(),re=R.getActiveMipmapLevel();R.setRenderTarget(Ae),R.getClearColor(H),ne=R.getClearAlpha(),ne<1&&R.setClearColor(16777215,.5),R.clear(),gt&&Oe.render(j);let me=R.toneMapping;R.toneMapping=Yn;let xe=Y.viewport;if(Y.viewport!==void 0&&(Y.viewport=void 0),T.setupLightsView(Y),Xe===!0&&te.setGlobalState(R.clippingPlanes,Y),Ai(b,j,Y),He.updateMultisampleRenderTarget(Ae),He.updateRenderTargetMipmap(Ae),Te.has("WEBGL_multisampled_render_to_texture")===!1){let Ce=!1;for(let $e=0,st=F.length;$e<st;$e++){let tt=F[$e],{object:xt,geometry:Ut,material:Fe,group:Vt}=tt;if(Fe.side===ln&&xt.layers.test(Y.layers)){let Et=Fe.side;Fe.side=jt,Fe.needsUpdate=!0,Os(xt,j,Y,Ut,Fe,Vt),Fe.side=Et,Fe.needsUpdate=!0,Ce=!0}}Ce===!0&&(He.updateMultisampleRenderTarget(Ae),He.updateRenderTargetMipmap(Ae))}R.setRenderTarget(P,K,re),R.setClearColor(H,ne),xe!==void 0&&(Y.viewport=xe),R.toneMapping=me}function Ai(b,F,j){let Y=F.isScene===!0?F.overrideMaterial:null;for(let $=0,Ae=b.length;$<Ae;$++){let ke=b[$],{object:P,geometry:K,group:re}=ke,me=ke.material;me.allowOverride===!0&&Y!==null&&(me=Y),P.layers.test(j.layers)&&Os(P,F,j,K,me,re)}}function Os(b,F,j,Y,$,Ae){D!==null&&$.isNodeMaterial&&D.setObject(b,$),b.onBeforeRender(R,F,j,Y,$,Ae),b.modelViewMatrix.multiplyMatrices(j.matrixWorldInverse,b.matrixWorld),b.normalMatrix.getNormalMatrix(b.modelViewMatrix),$.onBeforeRender(R,F,j,Y,b,Ae),$.transparent===!0&&$.side===ln&&$.forceSinglePass===!1?($.side=jt,$.needsUpdate=!0,R.renderBufferDirect(j,F,Y,$,b,Ae),$.side=yi,$.needsUpdate=!0,R.renderBufferDirect(j,F,Y,$,b,Ae),$.side=ln):R.renderBufferDirect(j,F,Y,$,b,Ae),b.onAfterRender(R,F,j,Y,$,Ae)}function Fs(b){let F=0;for(let j of b)j.texture!==null&&F++;return F}function rn(b,F,j){F.isScene!==!0&&(F=vt);let Y=Ue.get(b),$=T.state.lights,Ae=T.state.shadowsArray,ke=$.state.version,P=ae.getParameters(b,$.state,Ae,F,j,T.state.lightProbeGridArray),K=ae.getProgramCacheKey(P),re=Y.programs;Y.environment=b.isMeshStandardMaterial||b.isMeshLambertMaterial||b.isMeshPhongMaterial?F.environment:null,Y.fog=F.fog;let me=b.isMeshStandardMaterial||b.isMeshLambertMaterial&&!b.envMap||b.isMeshPhongMaterial&&!b.envMap;Y.envMap=A.get(b.envMap||Y.environment,me),Y.envMapRotation=Y.environment!==null&&b.envMap===null?F.environmentRotation:b.envMapRotation,re===void 0&&(b.addEventListener("dispose",it),re=new Map,Y.programs=re,Y.programVariants=new Map);let xe=re.get(K);if(xe!==void 0){if(Y.currentProgram===xe&&Y.lightsStateVersion===ke)return Ri(b,P),xe}else P.uniforms=ae.getUniforms(b),D!==null&&b.isNodeMaterial&&D.build(b,j,P),b.onBeforeCompile(P,R),xe=ae.acquireProgram(P,K),re.set(K,xe),Y.uniforms=P.uniforms;let Ce=Y.uniforms;return(!b.isShaderMaterial&&!b.isRawShaderMaterial||b.clipping===!0)&&(Ce.clippingPlanes=te.uniform),Ri(b,P),Y.needsLights=Dn(b),Y.lightsStateVersion=ke,Y.needsLights&&(Ce.ambientLightColor.value=$.state.ambient,Ce.sunLights.value=$.state.sun,Ce.sunLightShadows.value=$.state.sunShadow,Ce.directionalLights.value=$.state.directional,Ce.directionalLightShadows.value=$.state.directionalShadow,Ce.spotLights.value=$.state.spot,Ce.spotLightShadows.value=$.state.spotShadow,Ce.rectAreaLights.value=$.state.rectArea,Ce.ltc_1.value=$.state.rectAreaLTC1,Ce.ltc_2.value=$.state.rectAreaLTC2,Ce.pointLights.value=$.state.point,Ce.pointLightShadows.value=$.state.pointShadow,Ce.hemisphereLights.value=$.state.hemi,Ce.sunShadowMatrix.value=$.state.sunShadowMatrix,Ce.sunShadowCascade.value=$.state.sunShadowCascade,Ce.directionalShadowMatrix.value=$.state.directionalShadowMatrix,Ce.spotLightMatrix.value=$.state.spotLightMatrix,Ce.spotLightMap.value=$.state.spotLightMap,Ce.pointShadowMatrix.value=$.state.pointShadowMatrix),Y.numLightProbeGrids=Fs(T.state.lightProbeGridArray),Y.currentProgram=xe,Y.uniformsList=null,xe}function ea(b,F,j,Y,$){let Ae=Ue.get(b),ke=Ae.currentProgram.id+","+Y+","+$,P=Ae.programVariants.get(ke);return P===void 0?(P=rn(b,F,j),Ae.programVariants.set(ke,P)):(Ae.currentProgram=P,Ae.uniformsList=null,Ae.outputColorSpace=Y,Ae.toneMapping=$),P}function Bs(b){if(b.uniformsList===null){let F=b.currentProgram.getUniforms();b.uniformsList=Ts.seqWithValue(F.seq,b.uniforms)}return b.uniformsList}function Ri(b,F){let j=Ue.get(b);j.outputColorSpace=F.outputColorSpace,j.batching=F.batching,j.batchingColor=F.batchingColor,j.instancing=F.instancing,j.instancingColor=F.instancingColor,j.instancingMorph=F.instancingMorph,j.skinning=F.skinning,j.morphTargets=F.morphTargets,j.morphNormals=F.morphNormals,j.morphColors=F.morphColors,j.morphTargetsCount=F.morphTargetsCount,j.numClippingPlanes=F.numClippingPlanes,j.numIntersection=F.numClipIntersection,j.vertexAlphas=F.vertexAlphas,j.vertexTangents=F.vertexTangents,j.toneMapping=F.toneMapping}function Cl(b,F,j,Y,$){F.isScene!==!0&&(F=vt),He.resetTextureUnits();let Ae=F.fog,ke=Y.isMeshStandardMaterial||Y.isMeshLambertMaterial||Y.isMeshPhongMaterial?F.environment:null,P=z===null?R.outputColorSpace:z.isXRRenderTarget===!0?z.texture.colorSpace:_t.workingColorSpace,K=Y.isMeshStandardMaterial||Y.isMeshLambertMaterial&&!Y.envMap||Y.isMeshPhongMaterial&&!Y.envMap,re=A.get(Y.envMap||ke,K),me=Y.vertexColors===!0&&!!j.attributes.color&&j.attributes.color.itemSize===4,xe=!!j.attributes.tangent&&(!!Y.normalMap||Y.anisotropy>0),Ce=!!j.morphAttributes.position,$e=!!j.morphAttributes.normal,st=!!j.morphAttributes.color,tt=Yn;Y.toneMapped&&(z===null||z.isXRRenderTarget===!0)&&(tt=R.toneMapping);let xt=j.morphAttributes.position||j.morphAttributes.normal||j.morphAttributes.color,Ut=xt!==void 0?xt.length:0,Fe=Ue.get(Y),Vt=T.state.lights;if(Xe===!0&&(Qe===!0||b!==Q)){let Ot=b===Q&&Y.id===q;te.setState(Y,b,Ot)}let Et=!1,Un=!1;Y.version===Fe.__version?Fe.needsLights&&Fe.lightsStateVersion!==Vt.state.version||$.isBatchedMesh&&Fe.batching===!1||!$.isBatchedMesh&&Fe.batching===!0||$.isBatchedMesh&&Fe.batchingColor===!0&&$._colorsTexture===null||$.isBatchedMesh&&Fe.batchingColor===!1&&$._colorsTexture!==null||$.isInstancedMesh&&Fe.instancing===!1||!$.isInstancedMesh&&Fe.instancing===!0||$.isSkinnedMesh&&Fe.skinning===!1||!$.isSkinnedMesh&&Fe.skinning===!0||$.isInstancedMesh&&Fe.instancingColor===!0&&$.instanceColor===null||$.isInstancedMesh&&Fe.instancingColor===!1&&$.instanceColor!==null||$.isInstancedMesh&&Fe.instancingMorph===!0&&$.morphTexture===null||$.isInstancedMesh&&Fe.instancingMorph===!1&&$.morphTexture!==null||Fe.envMap!==re||Y.fog===!0&&Fe.fog!==Ae||Fe.numClippingPlanes!==void 0&&(Fe.numClippingPlanes!==te.numPlanes||Fe.numIntersection!==te.numIntersection)||Fe.vertexAlphas!==me||Fe.vertexTangents!==xe||Fe.morphTargets!==Ce||Fe.morphNormals!==$e||Fe.morphColors!==st||Fe.morphTargetsCount!==Ut||Fe.numLightProbeGrids!==Fs(T.state.lightProbeGridArray)?Et=!0:(Fe.outputColorSpace!==P||Fe.toneMapping!==tt)&&(Un=!0):(Et=!0,Fe.__version=Y.version);let Xt=Fe.currentProgram;(Et===!0||Un===!0)&&(Xt=Un===!0?ea(Y,F,$,P,tt):rn(Y,F,$),D&&Y.isNodeMaterial&&D.onUpdateProgram(Y,Xt,Fe));let ta=!1,ci=!1,Ci=!1,Tt=Xt.getUniforms(),Kt=Fe.uniforms;if(le.useProgram(Xt.program)&&(ta=!0,ci=!0,Ci=!0),Y.id!==q&&(q=Y.id,ci=!0),ta||Q!==b){le.buffers.depth.getReversed()&&b.reversedDepth!==!0&&(b._reversedDepth=!0,b.updateProjectionMatrix()),Tt.setValue(C,"projectionMatrix",b.projectionMatrix),Tt.setValue(C,"viewMatrix",b.matrixWorldInverse);let Yt=Tt.map.cameraPosition;Yt!==void 0&&Yt.setValue(C,ht.setFromMatrixPosition(b.matrixWorld)),we.logarithmicDepthBuffer&&Tt.setValue(C,"logDepthBufFC",2/(Math.log(b.far+1)/Math.LN2)),(Y.isMeshPhongMaterial||Y.isMeshToonMaterial||Y.isMeshLambertMaterial||Y.isMeshBasicMaterial||Y.isMeshStandardMaterial||Y.isShaderMaterial)&&Tt.setValue(C,"isOrthographic",b.isOrthographicCamera===!0),Q!==b&&(Q=b,ci=!0,Ci=!0)}if(Fe.needsLights&&(Vt.state.sunShadowMap.length>0&&Tt.setValue(C,"sunShadowMap",Vt.state.sunShadowMap,He),Vt.state.directionalShadowMap.length>0&&Tt.setValue(C,"directionalShadowMap",Vt.state.directionalShadowMap,He),Vt.state.spotShadowMap.length>0&&Tt.setValue(C,"spotShadowMap",Vt.state.spotShadowMap,He),Vt.state.pointShadowMap.length>0&&Tt.setValue(C,"pointShadowMap",Vt.state.pointShadowMap,He)),$.isSkinnedMesh){Tt.setOptional(C,$,"bindMatrix"),Tt.setOptional(C,$,"bindMatrixInverse");let Ot=$.skeleton;Ot&&(Ot.boneTexture===null&&Ot.computeBoneTexture(),Tt.setValue(C,"boneTexture",Ot.boneTexture,He))}$.isBatchedMesh&&(Tt.setOptional(C,$,"batchingTexture"),Tt.setValue(C,"batchingTexture",$._matricesTexture,He),Tt.setOptional(C,$,"batchingIdTexture"),Tt.setValue(C,"batchingIdTexture",$._indirectTexture,He),Tt.setOptional(C,$,"batchingColorTexture"),$._colorsTexture!==null&&Tt.setValue(C,"batchingColorTexture",$._colorsTexture,He));let Sn=j.morphAttributes;if((Sn.position!==void 0||Sn.normal!==void 0||Sn.color!==void 0)&&N.update($,j,Xt),(ci||Fe.receiveShadow!==$.receiveShadow)&&(Fe.receiveShadow=$.receiveShadow,Tt.setValue(C,"receiveShadow",$.receiveShadow)),(Y.isMeshStandardMaterial||Y.isMeshLambertMaterial||Y.isMeshPhongMaterial)&&Y.envMap===null&&F.environment!==null&&(Kt.envMapIntensity.value=F.environmentIntensity),Kt.dfgLUT!==void 0&&(Kt.dfgLUT.value=Fm()),ci){if(Tt.setValue(C,"toneMappingExposure",R.toneMappingExposure),Fe.needsLights&&Pl(Kt,Ci),Ae&&Y.fog===!0&&oe.refreshFogUniforms(Kt,Ae),oe.refreshMaterialUniforms(Kt,Y,se,ce,T.state.transmissionRenderTarget[b.id]),Fe.needsLights&&Fe.numLightProbeGrids>0){let Ot=v,Yt=0;for(let On of T.state.lightProbeGridArray)On.texture!==null&&(Ot.textures[Yt]=On.texture,Ot.min[Yt]=On.boundingBox.min,Ot.max[Yt]=On.boundingBox.max,Ot.resolution[Yt]=On.resolution,Ot.intensity[Yt]=On.intensity,Yt++);for(let On in Ot)Ot[On].length=Yt;Kt.probesSH.value=Ot.textures,Kt.probesMin.value=Ot.min,Kt.probesMax.value=Ot.max,Kt.probesResolution.value=Ot.resolution,Kt.probesIntensity.value=Ot.intensity}Ts.upload(C,Bs(Fe),Kt,He)}if(Y.isShaderMaterial&&Y.uniformsNeedUpdate===!0&&(Ts.upload(C,Bs(Fe),Kt,He),Y.uniformsNeedUpdate=!1),Y.isSpriteMaterial&&Tt.setValue(C,"center",$.center),Tt.setValue(C,"modelViewMatrix",$.modelViewMatrix),Tt.setValue(C,"normalMatrix",$.normalMatrix),Tt.setValue(C,"modelMatrix",$.matrixWorld),Y.uniformsGroups!==void 0){let Ot=Y.uniformsGroups;for(let Yt=0,On=Ot.length;Yt<On;Yt++){let uh=Ot[Yt];Pe.update(uh,Xt),Pe.bind(uh,Xt)}}return Xt}function Pl(b,F){b.ambientLightColor.needsUpdate=F,b.sunLights.needsUpdate=F,b.sunLightShadows.needsUpdate=F,b.directionalLights.needsUpdate=F,b.directionalLightShadows.needsUpdate=F,b.pointLights.needsUpdate=F,b.pointLightShadows.needsUpdate=F,b.spotLights.needsUpdate=F,b.spotLightShadows.needsUpdate=F,b.rectAreaLights.needsUpdate=F,b.hemisphereLights.needsUpdate=F}function Dn(b){return b.isMeshLambertMaterial||b.isMeshToonMaterial||b.isMeshPhongMaterial||b.isMeshStandardMaterial||b.isShadowMaterial||b.isShaderMaterial&&b.lights===!0}this.getActiveCubeFace=function(){return J},this.getActiveMipmapLevel=function(){return G},this.getRenderTarget=function(){return z},this.setRenderTargetTextures=function(b,F,j){let Y=Ue.get(b);Y.__autoAllocateDepthBuffer=b.resolveDepthBuffer===!1,Y.__autoAllocateDepthBuffer===!1&&(Y.__useRenderToTexture=!1),Ue.get(b.texture).__webglTexture=F,Ue.get(b.depthTexture).__webglTexture=Y.__autoAllocateDepthBuffer?void 0:j,Y.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(b,F){let j=Ue.get(b);j.__webglFramebuffer=F,j.__useDefaultFramebuffer=F===void 0},this.setRenderTarget=function(b,F=0,j=0){z=b,J=F,G=j;let Y=null,$=!1,Ae=!1;if(b){let P=Ue.get(b);if(P.__useDefaultFramebuffer!==void 0){le.bindFramebuffer(C.FRAMEBUFFER,P.__webglFramebuffer),k.copy(b.viewport),he.copy(b.scissor),W=b.scissorTest,le.viewport(k),le.scissor(he),le.setScissorTest(W),q=-1;return}else if(P.__webglFramebuffer===void 0)He.setupRenderTarget(b);else if(P.__hasExternalTextures)He.rebindTextures(b,Ue.get(b.texture).__webglTexture,Ue.get(b.depthTexture).__webglTexture);else if(b.depthBuffer){let me=b.depthTexture;if(P.__boundDepthTexture!==me){if(me!==null&&Ue.has(me)&&(b.width!==me.image.width||b.height!==me.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");He.setupDepthRenderbuffer(b)}}let K=b.texture;(K.isData3DTexture||K.isDataArrayTexture||K.isCompressedArrayTexture)&&(Ae=!0);let re=Ue.get(b).__webglFramebuffer;b.isWebGLCubeRenderTarget?(Array.isArray(re[F])?Y=re[F][j]:Y=re[F],$=!0):b.samples>0&&He.useMultisampledRTT(b)===!1?Y=Ue.get(b).__webglMultisampledFramebuffer:Array.isArray(re)?Y=re[j]:Y=re,k.copy(b.viewport),he.copy(b.scissor),W=b.scissorTest}else k.copy(_e).multiplyScalar(se).round(),he.copy(Ve).multiplyScalar(se).round(),W=Ye;if(j!==0&&(Y=U),le.bindFramebuffer(C.FRAMEBUFFER,Y)&&le.drawBuffers(b,Y),le.viewport(k),le.scissor(he),le.setScissorTest(W),$){let P=Ue.get(b.texture);C.framebufferTexture2D(C.FRAMEBUFFER,C.COLOR_ATTACHMENT0,C.TEXTURE_CUBE_MAP_POSITIVE_X+F,P.__webglTexture,j)}else if(Ae){let P=F;for(let K=0;K<b.textures.length;K++){let re=Ue.get(b.textures[K]);C.framebufferTextureLayer(C.FRAMEBUFFER,C.COLOR_ATTACHMENT0+K,re.__webglTexture,j,P)}}else if(b!==null&&j!==0){let P=Ue.get(b.texture);C.framebufferTexture2D(C.FRAMEBUFFER,C.COLOR_ATTACHMENT0,C.TEXTURE_2D,P.__webglTexture,j)}q=-1};function $i(b){let F=Ue.get(b);return(F.__readFormat!==b.format||F.__readType!==b.type)&&(F.__readFormat=b.format,F.__readType=b.type,F.__formatReadable=we.textureFormatReadable(b.format),F.__typeReadable=we.textureTypeReadable(b.type)),F}this.readRenderTargetPixels=function(b,F,j,Y,$,Ae,ke,P=0){if(!(b&&b.isWebGLRenderTarget)){et("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let K=Ue.get(b).__webglFramebuffer;if(b.isWebGLCubeRenderTarget&&ke!==void 0&&(K=K[ke]),Array.isArray(K)&&(K=K[0]),K){let re=le.getBoundFramebuffer(C.READ_FRAMEBUFFER);le.bindFramebuffer(C.READ_FRAMEBUFFER,K);try{let me=b.textures[P],xe=me.format,Ce=me.type;b.textures.length>1&&C.readBuffer(C.COLOR_ATTACHMENT0+P);let $e=$i(me);if($e.__formatReadable===!1){et("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if($e.__typeReadable===!1){et("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}F>=0&&F<=b.width-Y&&j>=0&&j<=b.height-$&&C.readPixels(F,j,Y,$,ye.convert(xe),ye.convert(Ce),Ae)}finally{le.bindFramebuffer(C.READ_FRAMEBUFFER,re)}}},this.readRenderTargetPixelsAsync=async function(b,F,j,Y,$,Ae,ke,P=0){if(!(b&&b.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let K=Ue.get(b).__webglFramebuffer;if(b.isWebGLCubeRenderTarget&&ke!==void 0&&(K=K[ke]),Array.isArray(K)&&(K=K[0]),K)if(F>=0&&F<=b.width-Y&&j>=0&&j<=b.height-$){let re=le.getBoundFramebuffer(C.READ_FRAMEBUFFER);le.bindFramebuffer(C.READ_FRAMEBUFFER,K);let me=b.textures[P],xe=me.format,Ce=me.type;b.textures.length>1&&C.readBuffer(C.COLOR_ATTACHMENT0+P);let $e=$i(me);if($e.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if($e.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let st=C.createBuffer();C.bindBuffer(C.PIXEL_PACK_BUFFER,st),C.bufferData(C.PIXEL_PACK_BUFFER,Ae.byteLength,C.STREAM_READ),C.readPixels(F,j,Y,$,ye.convert(xe),ye.convert(Ce),0),C.bindBuffer(C.PIXEL_PACK_BUFFER,null),le.bindFramebuffer(C.READ_FRAMEBUFFER,re);let tt=C.fenceSync(C.SYNC_GPU_COMMANDS_COMPLETE,0);return C.flush(),await Nu(C,tt,4),C.bindBuffer(C.PIXEL_PACK_BUFFER,st),C.getBufferSubData(C.PIXEL_PACK_BUFFER,0,Ae),C.bindBuffer(C.PIXEL_PACK_BUFFER,null),C.deleteBuffer(st),C.deleteSync(tt),Ae}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(b,F=null,j=0){let Y=Math.pow(2,-j),$=Math.floor(b.image.width*Y),Ae=Math.floor(b.image.height*Y),ke=F!==null?F.x:0,P=F!==null?F.y:0;He.setTexture2D(b,0),le.activeTexture(C.TEXTURE0),C.copyTexSubImage2D(C.TEXTURE_2D,j,0,0,ke,P,$,Ae),le.unbindTexture()},this.copyTextureToTexture=function(b,F,j=null,Y=null,$=0,Ae=0){let ke,P,K,re,me,xe,Ce,$e,st,tt=b.isCompressedTexture?b.mipmaps[Ae]:b.image;if(j!==null)ke=j.max.x-j.min.x,P=j.max.y-j.min.y,K=j.isBox3?j.max.z-j.min.z:1,re=j.min.x,me=j.min.y,xe=j.isBox3?j.min.z:0;else{let Tt=Math.pow(2,-$);ke=Math.floor(b.width*Tt),P=Math.floor(b.height*Tt),b.isDataArrayTexture?K=tt.depth:b.isData3DTexture?K=Math.floor(tt.depth*Tt):K=1,re=0,me=0,xe=0}Y!==null?(Ce=Y.x,$e=Y.y,st=Y.z):(Ce=0,$e=0,st=0);let xt=ye.convert(F.format),Ut=ye.convert(F.type),Fe;F.isData3DTexture?(He.setTexture3D(F,0),Fe=C.TEXTURE_3D):F.isDataArrayTexture||F.isCompressedArrayTexture?(He.setTexture2DArray(F,0),Fe=C.TEXTURE_2D_ARRAY):(He.setTexture2D(F,0),Fe=C.TEXTURE_2D),le.activeTexture(C.TEXTURE0),le.pixelStorei(C.UNPACK_FLIP_Y_WEBGL,F.flipY),le.pixelStorei(C.UNPACK_PREMULTIPLY_ALPHA_WEBGL,F.premultiplyAlpha),le.pixelStorei(C.UNPACK_ALIGNMENT,F.unpackAlignment);let Vt=le.getParameter(C.UNPACK_ROW_LENGTH),Et=le.getParameter(C.UNPACK_IMAGE_HEIGHT),Un=le.getParameter(C.UNPACK_SKIP_PIXELS),Xt=le.getParameter(C.UNPACK_SKIP_ROWS),ta=le.getParameter(C.UNPACK_SKIP_IMAGES);le.pixelStorei(C.UNPACK_ROW_LENGTH,tt.width),le.pixelStorei(C.UNPACK_IMAGE_HEIGHT,tt.height),le.pixelStorei(C.UNPACK_SKIP_PIXELS,re),le.pixelStorei(C.UNPACK_SKIP_ROWS,me),le.pixelStorei(C.UNPACK_SKIP_IMAGES,xe);let ci=b.isDataArrayTexture||b.isData3DTexture,Ci=F.isDataArrayTexture||F.isData3DTexture;if(b.isDepthTexture){let Tt=Ue.get(b),Kt=Ue.get(F),Sn=Ue.get(Tt.__renderTarget),Ot=Ue.get(Kt.__renderTarget);le.bindFramebuffer(C.READ_FRAMEBUFFER,Sn.__webglFramebuffer),le.bindFramebuffer(C.DRAW_FRAMEBUFFER,Ot.__webglFramebuffer);for(let Yt=0;Yt<K;Yt++)ci&&(C.framebufferTextureLayer(C.READ_FRAMEBUFFER,C.COLOR_ATTACHMENT0,Ue.get(b).__webglTexture,$,xe+Yt),C.framebufferTextureLayer(C.DRAW_FRAMEBUFFER,C.COLOR_ATTACHMENT0,Ue.get(F).__webglTexture,Ae,st+Yt)),C.blitFramebuffer(re,me,re+ke,me+P,Ce,$e,Ce+ke,$e+P,C.DEPTH_BUFFER_BIT,C.NEAREST);le.bindFramebuffer(C.READ_FRAMEBUFFER,null),le.bindFramebuffer(C.DRAW_FRAMEBUFFER,null)}else if($!==0||b.isRenderTargetTexture||Ue.has(b)){let Tt=Ue.get(b),Kt=Ue.get(F);le.bindFramebuffer(C.READ_FRAMEBUFFER,B),le.bindFramebuffer(C.DRAW_FRAMEBUFFER,V);for(let Sn=0;Sn<K;Sn++)ci?C.framebufferTextureLayer(C.READ_FRAMEBUFFER,C.COLOR_ATTACHMENT0,Tt.__webglTexture,$,xe+Sn):C.framebufferTexture2D(C.READ_FRAMEBUFFER,C.COLOR_ATTACHMENT0,C.TEXTURE_2D,Tt.__webglTexture,$),Ci?C.framebufferTextureLayer(C.DRAW_FRAMEBUFFER,C.COLOR_ATTACHMENT0,Kt.__webglTexture,Ae,st+Sn):C.framebufferTexture2D(C.DRAW_FRAMEBUFFER,C.COLOR_ATTACHMENT0,C.TEXTURE_2D,Kt.__webglTexture,Ae),$!==0?C.blitFramebuffer(re,me,re+ke,me+P,Ce,$e,Ce+ke,$e+P,C.COLOR_BUFFER_BIT,C.NEAREST):Ci?C.copyTexSubImage3D(Fe,Ae,Ce,$e,st+Sn,re,me,ke,P):C.copyTexSubImage2D(Fe,Ae,Ce,$e,re,me,ke,P);le.bindFramebuffer(C.READ_FRAMEBUFFER,null),le.bindFramebuffer(C.DRAW_FRAMEBUFFER,null)}else Ci?b.isDataTexture||b.isData3DTexture?C.texSubImage3D(Fe,Ae,Ce,$e,st,ke,P,K,xt,Ut,tt.data):F.isCompressedArrayTexture?C.compressedTexSubImage3D(Fe,Ae,Ce,$e,st,tt.width,tt.height,K,xt,tt.data):C.texSubImage3D(Fe,Ae,Ce,$e,st,ke,P,K,xt,Ut,tt):b.isDataTexture?C.texSubImage2D(C.TEXTURE_2D,Ae,Ce,$e,ke,P,xt,Ut,tt.data):b.isCompressedTexture?C.compressedTexSubImage2D(C.TEXTURE_2D,Ae,Ce,$e,tt.width,tt.height,xt,tt.data):C.texSubImage2D(C.TEXTURE_2D,Ae,Ce,$e,ke,P,xt,Ut,tt);le.pixelStorei(C.UNPACK_ROW_LENGTH,Vt),le.pixelStorei(C.UNPACK_IMAGE_HEIGHT,Et),le.pixelStorei(C.UNPACK_SKIP_PIXELS,Un),le.pixelStorei(C.UNPACK_SKIP_ROWS,Xt),le.pixelStorei(C.UNPACK_SKIP_IMAGES,ta),Ae===0&&F.generateMipmaps===!0&&F.mipmapsAutoUpdate===!0&&C.generateMipmap(Fe),le.unbindTexture()},this.initRenderTarget=function(b){Ue.get(b).__webglFramebuffer===void 0&&He.setupRenderTarget(b)},this.initTexture=function(b){b.isCubeTexture?He.setTextureCube(b,0):b.isData3DTexture?He.setTexture3D(b,0):b.isDataArrayTexture||b.isCompressedArrayTexture?He.setTexture2DArray(b,0):He.setTexture2D(b,0),le.unbindTexture()},this.resetState=function(){J=0,G=0,z=null,le.reset(),Re.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return _n}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=_t._getDrawingBufferColorSpace(e),t.unpackColorSpace=_t._getUnpackColorSpace()}};var bi=[{id:"twilight",label:"Post-Rain Twilight",skyZenith:new ie(462116),skyMid:new ie(1450570),skyHorizon:new ie(3811924),cityGlow:new ie(16734858),fogColor:new ie(1185580),fogDensity:.00145,ambientColor:new ie(5926824),ambientIntensity:.85,hemiSky:new ie(4875960),hemiGround:new ie(3810352),hemiIntensity:1.05,dirColor:new ie(10206463),dirIntensity:.95,dirPos:new O(-120,190,-140),billboardBoost:1.12,windowEmissive:1.15,wetness:.78,bloomStrength:.3,bloomThreshold:1.06,exposure:1.06,stars:.18},{id:"night",label:"Midnight Neon",skyZenith:new ie(132109),skyMid:new ie(527648),skyHorizon:new ie(1906742),cityGlow:new ie(16726136),fogColor:new ie(592922),fogDensity:.00145,ambientColor:new ie(4280448),ambientIntensity:.65,hemiSky:new ie(2635364),hemiGround:new ie(4006454),hemiIntensity:.85,dirColor:new ie(8037119),dirIntensity:.55,dirPos:new O(100,210,-80),billboardBoost:1.24,windowEmissive:1.32,wetness:.85,bloomStrength:.36,bloomThreshold:1.02,exposure:1.1,stars:.32},{id:"sunset",label:"Manhattan Golden Hour",skyZenith:new ie(1518430),skyMid:new ie(8012376),skyHorizon:new ie(16026439),cityGlow:new ie(16751701),fogColor:new ie(4994376),fogDensity:.0011,ambientColor:new ie(13668988),ambientIntensity:.95,hemiSky:new ie(16758144),hemiGround:new ie(4667464),hemiIntensity:1.15,dirColor:new ie(16754534),dirIntensity:2.2,dirPos:new O(-240,88,60),billboardBoost:1.04,windowEmissive:.65,wetness:.42,bloomStrength:.24,bloomThreshold:1.12,exposure:1.02,stars:0},{id:"day",label:"Crisp Midtown Daylight",skyZenith:new ie(1990840),skyMid:new ie(6200288),skyHorizon:new ie(12901106),cityGlow:new ie(15660543),fogColor:new ie(10929378),fogDensity:68e-5,ambientColor:new ie(13163775),ambientIntensity:1.1,hemiSky:new ie(11064575),hemiGround:new ie(6184024),hemiIntensity:1.25,dirColor:new ie(16774370),dirIntensity:2.65,dirPos:new O(160,260,110),billboardBoost:.92,windowEmissive:.14,wetness:.12,bloomStrength:.14,bloomThreshold:1.25,exposure:.98,stars:0}],ml=class{constructor(e,t){this.scene=e,this.renderer=t,this.modeIndex=0,this.raining=!1,this.rainIntensity=0,this.wetness=bi[0].wetness,this._createSkyDome(),this._createLights(),this._createEnvMap(),this._createRain(),this.applyMode(0)}_createSkyDome(){let e=new Nt(950,32,20);this.skyUniforms={uZenith:{value:new ie(462116)},uMid:{value:new ie(1450570)},uHorizon:{value:new ie(3811924)},uCityGlow:{value:new ie(16734858)},uStars:{value:.45},uTime:{value:0}};let t=new Bt({side:jt,depthWrite:!1,fog:!1,uniforms:this.skyUniforms,vertexShader:`
        varying vec3 vWorldDir;
        void main() {
          vec4 wp = modelMatrix * vec4(position, 1.0);
          vWorldDir = normalize(position);
          gl_Position = projectionMatrix * viewMatrix * wp;
        }
      `,fragmentShader:`
        uniform vec3 uZenith;
        uniform vec3 uMid;
        uniform vec3 uHorizon;
        uniform vec3 uCityGlow;
        uniform float uStars;
        uniform float uTime;
        varying vec3 vWorldDir;

        float hash21(vec2 p) {
          p = fract(p * vec2(234.34, 435.345));
          p += dot(p, p + 34.23);
          return fract(p.x * p.y);
        }

        float noise2(vec2 p) {
          vec2 i = floor(p);
          vec2 f = fract(p);
          f = f * f * (3.0 - 2.0 * f);
          float a = hash21(i);
          float b = hash21(i + vec2(1.0, 0.0));
          float c = hash21(i + vec2(0.0, 1.0));
          float d = hash21(i + vec2(1.0, 1.0));
          return mix(mix(a, b, f.x), mix(c, d, f.x), f.y);
        }

        void main() {
          vec3 d = normalize(vWorldDir);
          float h = clamp(d.y, 0.0, 1.0);
          vec3 col = mix(uHorizon, uMid, smoothstep(0.0, 0.24, h));
          col = mix(col, uZenith, smoothstep(0.20, 0.78, h));

          // Soft high-altitude Midtown clouds catching Times Square city glow from below
          if (h > 0.03) {
            vec2 cuv = d.xz / (h + 0.18) * 1.4 + vec2(uTime * 0.008, uTime * 0.004);
            float cl = noise2(cuv) * 0.6 + noise2(cuv * 2.3 + 4.1) * 0.4;
            float cloudMask = smoothstep(0.48, 0.82, cl) * smoothstep(0.03, 0.22, h) * (1.0 - smoothstep(0.6, 0.98, h));
            col += uCityGlow * cloudMask * 0.16;
          }

          // Subtle Manhattan light-pollution band right above the skyline
          float glowBand = exp(-h * 11.0);
          col += uCityGlow * glowBand * 0.14;

          // Subtle realistic pinpoint stars near zenith (circular, anti-aliased \u2014 never square blocks!)
          if (uStars > 0.01 && h > 0.28) {
            vec2 sp = d.xz / (h + 0.35) * 260.0;
            vec2 cell = floor(sp);
            vec2 f = fract(sp) - 0.5;
            float st = hash21(cell);
            if (st > 0.994) {
              float dist = length(f);
              float dotStar = 1.0 - smoothstep(0.05, 0.22, dist);
              float tw = 0.6 + 0.4 * sin(uTime * 2.2 + st * 900.0);
              col += vec3(0.85, 0.92, 1.0) * dotStar * tw * uStars * smoothstep(0.28, 0.62, h);
            }
          }

          gl_FragColor = vec4(col, 1.0);
        }
      `});this.skyMesh=new be(e,t),this.skyMesh.frustumCulled=!1,this.scene.add(this.skyMesh)}_createLights(){this.ambient=new Rr(5926824,.85),this.scene.add(this.ambient),this.hemi=new Er(4875960,3810352,1.05),this.scene.add(this.hemi),this.dirLight=new Ar(10206463,.95),this.dirLight.position.set(-120,190,-140),this.dirLight.castShadow=!0,this.dirLight.shadow.mapSize.set(2048,2048),this.dirLight.shadow.camera.near=20,this.dirLight.shadow.camera.far=520;let e=195;this.dirLight.shadow.camera.left=-e,this.dirLight.shadow.camera.right=e,this.dirLight.shadow.camera.top=e,this.dirLight.shadow.camera.bottom=-e,this.dirLight.shadow.bias=-5e-4,this.scene.add(this.dirLight),this.neonLights=[];let t=[{pos:[-16,10,-168],color:16718396,intensity:42,dist:62},{pos:[-20,26,-196],color:16722757,intensity:50,dist:75},{pos:[12,22,-182],color:3716863,intensity:48,dist:72},{pos:[-8,24,-70],color:5282047,intensity:65,dist:85},{pos:[12,20,-68],color:16758861,intensity:52,dist:75},{pos:[4,18,-22],color:16731558,intensity:52,dist:72},{pos:[2,18,28],color:16754722,intensity:52,dist:75},{pos:[14,18,102],color:4572415,intensity:52,dist:78},{pos:[44,24,142],color:1747199,intensity:60,dist:82},{pos:[21,24,150],color:16729207,intensity:58,dist:82},{pos:[0,22,198],color:16761941,intensity:52,dist:80}];for(let n of t){let s=new Hi(n.color,n.intensity,n.dist,1.65);s.position.set(n.pos[0],n.pos[1],n.pos[2]),s.userData.baseIntensity=n.intensity,this.scene.add(s),this.neonLights.push(s)}}_createEnvMap(){let n=document.createElement("canvas");n.width=512,n.height=256;let s=n.getContext("2d"),r=s.createLinearGradient(0,0,0,256);r.addColorStop(0,"#070e26"),r.addColorStop(.32,"#172348"),r.addColorStop(.48,"#382a52"),r.addColorStop(.52,"#1c1824"),r.addColorStop(1,"#0b0c12"),s.fillStyle=r,s.fillRect(0,0,512,256);let a=["#ff2455","#00d8ff","#ffbb22","#ff44cc","#ffffff","#22ff99","#3377ff","#ff5511"];for(let c=0;c<42;c++){let h=c*37%512,d=256*(.24+c*19%24*.01),u=12+c*13%34,f=14+c*11%38;s.fillStyle=a[c%a.length],s.globalAlpha=.65,s.fillRect(h,d,u,f)}s.globalAlpha=1;let o=new Lt(n);o.mapping=Vi,o.colorSpace=yt;let l=new ws(this.renderer);l.compileEquirectangularShader(),this.envRT=l.fromEquirectangular(o),this.scene.environment=this.envRT.texture,o.dispose(),l.dispose()}_createRain(){let t=new Float32Array(15600),n=new Float32Array(2600*2),s=85,r=58;for(let l=0;l<2600;l++){let c=(Math.random()-.5)*s,h=Math.random()*r,d=(Math.random()-.5)*s,u=1.05+Math.random()*.75,f=l*6;t[f]=c,t[f+1]=h,t[f+2]=d,t[f+3]=c+.08,t[f+4]=h-u,t[f+5]=d+.06,n[l*2]=Math.random(),n[l*2+1]=n[l*2]}let a=new bt;a.setAttribute("position",new ot(t,3)),a.setAttribute("aSeed",new ot(n,1)),this.rainUniforms={uTime:{value:0},uCenter:{value:new O},uOpacity:{value:0},uSpread:{value:s},uHeight:{value:r}};let o=new Bt({transparent:!0,depthWrite:!1,blending:Xn,uniforms:this.rainUniforms,vertexShader:`
        attribute float aSeed;
        uniform float uTime;
        uniform vec3 uCenter;
        uniform float uSpread;
        uniform float uHeight;
        varying float vAlpha;
        void main() {
          vec3 p = position;
          float speed = 28.0 + aSeed * 12.0;
          p.y = mod(p.y - uTime * speed, uHeight);
          // Wrap smoothly around camera XZ
          p.x = mod(p.x - uCenter.x + uSpread * 0.5, uSpread) - uSpread * 0.5 + uCenter.x;
          p.z = mod(p.z - uCenter.z + uSpread * 0.5, uSpread) - uSpread * 0.5 + uCenter.z;
          p.y += max(0.0, uCenter.y - 10.0);
          float d = length(p.xz - uCenter.xz) / (uSpread * 0.5);
          vAlpha = (1.0 - smoothstep(0.45, 1.0, d)) * smoothstep(0.0, 2.0, p.y);
          gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.0);
        }
      `,fragmentShader:`
        uniform float uOpacity;
        varying float vAlpha;
        void main() {
          gl_FragColor = vec4(0.72, 0.82, 1.0, vAlpha * uOpacity * 0.42);
        }
      `});this.rainMesh=new or(a,o),this.rainMesh.frustumCulled=!1,this.rainMesh.visible=!1,this.scene.add(this.rainMesh)}get currentMode(){return bi[this.modeIndex]}applyMode(e){this.modeIndex=(e%bi.length+bi.length)%bi.length;let t=this.currentMode;this.skyUniforms.uZenith.value.copy(t.skyZenith),this.skyUniforms.uMid.value.copy(t.skyMid),this.skyUniforms.uHorizon.value.copy(t.skyHorizon),this.skyUniforms.uCityGlow.value.copy(t.cityGlow),this.skyUniforms.uStars.value=t.stars,this.scene.fog?(this.scene.fog.color.copy(t.fogColor),this.scene.fog.density=t.fogDensity+(this.raining?55e-5:0)):this.scene.fog=new tr(t.fogColor.getHex(),t.fogDensity),this.scene.background=t.fogColor.clone(),this.ambient.color.copy(t.ambientColor),this.ambient.intensity=t.ambientIntensity,this.hemi.color.copy(t.hemiSky),this.hemi.groundColor.copy(t.hemiGround),this.hemi.intensity=t.hemiIntensity,this.dirLight.color.copy(t.dirColor),this.dirLight.intensity=t.dirIntensity,this.dirLight.position.copy(t.dirPos);let n=t.id==="day"?.22:t.id==="sunset"?.65:t.id==="night"?1.25:1;for(let s of this.neonLights)s.intensity=s.userData.baseIntensity*n;return this.renderer.toneMappingExposure=t.exposure,this.wetness=this.raining?Math.max(t.wetness,.94):t.wetness,t}cycleTimeOfDay(){return this.applyMode(this.modeIndex+1)}setRainImmediate(e){this.raining=!!e,this.rainIntensity=this.raining?1:0,this.rainMesh.visible=this.raining,this.rainUniforms.uOpacity.value=this.rainIntensity,this.applyMode(this.modeIndex)}toggleRain(){return this.raining=!this.raining,this.applyMode(this.modeIndex),this.raining}update(e,t,n){this.skyUniforms.uTime.value=e,this.skyMesh.position.set(n.x,0,n.z);let s=this.currentMode,r=s.id==="day"?.22:s.id==="sunset"?.65:s.id==="night"?1.25:1;for(let l=0;l<this.neonLights.length;l++){let c=this.neonLights[l],h=.9+.14*Math.sin(e*(1.3+l*.27)+l*1.9);c.intensity=c.userData.baseIntensity*r*h}let a=this.raining?1:0;this.rainIntensity+=(a-this.rainIntensity)*Math.min(1,t*2.5),this.rainMesh.visible=this.rainIntensity>.01,this.rainMesh.visible&&(this.rainUniforms.uTime.value=e,this.rainUniforms.uCenter.value.copy(n),this.rainUniforms.uOpacity.value=this.rainIntensity);let o=this.raining?.95:s.wetness;this.wetness+=(o-this.wetness)*Math.min(1,t*1.8)}};var Cs={name:"CopyShader",uniforms:{tDiffuse:{value:null},opacity:{value:1}},vertexShader:`

		varying vec2 vUv;

		void main() {

			vUv = uv;
			gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );

		}`,fragmentShader:`

		uniform float opacity;

		uniform sampler2D tDiffuse;

		varying vec2 vUv;

		void main() {

			vec4 texel = texture2D( tDiffuse, vUv );
			gl_FragColor = opacity * texel;


		}`};var gn=class{constructor(){this.isPass=!0,this.enabled=!0,this.needsSwap=!0,this.clear=!1,this.renderToScreen=!1}setSize(){}render(){console.error("THREE.Pass: .render() must be implemented in derived pass.")}dispose(){}},Bm=new zi(-1,1,1,-1,0,1),eh=class extends bt{constructor(){super(),this.setAttribute("position",new ut([-1,3,0,-1,-1,0,3,-1,0],3)),this.setAttribute("uv",new ut([0,2,0,0,2,0],2))}},Hm=new eh,Ei=class{constructor(e){this._mesh=new be(Hm,e)}dispose(){this._mesh.geometry.dispose()}render(e){e.render(this._mesh,Bm)}get material(){return this._mesh.material}set material(e){this._mesh.material=e}};var gl=class extends gn{constructor(e,t="tDiffuse"){super(),this.textureID=t,this.uniforms=null,this.material=null,e instanceof Bt?(this.uniforms=e.uniforms,this.material=e):e&&(this.uniforms=li.clone(e.uniforms),this.material=new Bt({name:e.name!==void 0?e.name:"unspecified",defines:Object.assign({},e.defines),uniforms:this.uniforms,vertexShader:e.vertexShader,fragmentShader:e.fragmentShader})),this._fsQuad=new Ei(this.material)}render(e,t,n){this.uniforms[this.textureID]&&(this.uniforms[this.textureID].value=n.texture),this._fsQuad.material=this.material,this.renderToScreen?(e.setRenderTarget(null),this._fsQuad.render(e)):(e.setRenderTarget(t),this.clear&&e.clear(e.autoClearColor,e.autoClearDepth,e.autoClearStencil),this._fsQuad.render(e))}dispose(){this.material.dispose(),this._fsQuad.dispose()}};var qr=class extends gn{constructor(e,t){super(),this.scene=e,this.camera=t,this.clear=!0,this.needsSwap=!1,this.inverse=!1}render(e,t,n){let s=e.getContext(),r=e.state;r.buffers.color.setMask(!1),r.buffers.depth.setMask(!1),r.buffers.color.setLocked(!0),r.buffers.depth.setLocked(!0);let a,o;this.inverse?(a=0,o=1):(a=1,o=0),r.buffers.stencil.setTest(!0),r.buffers.stencil.setOp(s.REPLACE,s.REPLACE,s.REPLACE),r.buffers.stencil.setFunc(s.ALWAYS,a,4294967295),r.buffers.stencil.setClear(o),r.buffers.stencil.setLocked(!0),e.setRenderTarget(n),this.clear&&e.clear(),e.render(this.scene,this.camera),e.setRenderTarget(t),this.clear&&e.clear(),e.render(this.scene,this.camera),r.buffers.color.setLocked(!1),r.buffers.depth.setLocked(!1),r.buffers.color.setMask(!0),r.buffers.depth.setMask(!0),r.buffers.stencil.setLocked(!1),r.buffers.stencil.setFunc(s.EQUAL,1,4294967295),r.buffers.stencil.setOp(s.KEEP,s.KEEP,s.KEEP),r.buffers.stencil.setLocked(!0)}},xl=class extends gn{constructor(){super(),this.needsSwap=!1}render(e){e.state.buffers.stencil.setLocked(!1),e.state.buffers.stencil.setTest(!1)}};var _l=class{constructor(e,t){if(this.renderer=e,this._pixelRatio=e.getPixelRatio(),t===void 0){let n=e.getSize(new Ee);this._width=n.width,this._height=n.height,t=new Gt(this._width*this._pixelRatio,this._height*this._pixelRatio,{type:qt}),t.texture.name="EffectComposer.rt1"}else this._width=t.width,this._height=t.height;this.renderTarget1=t,this.renderTarget2=t.clone(),this.renderTarget2.texture.name="EffectComposer.rt2",this.writeBuffer=this.renderTarget1,this.readBuffer=this.renderTarget2,this.renderToScreen=!0,this.passes=[],this.copyPass=new gl(Cs),this.copyPass.material.blending=si,this.timer=new Cr}swapBuffers(){let e=this.readBuffer;this.readBuffer=this.writeBuffer,this.writeBuffer=e}addPass(e){this.passes.push(e),e.setSize(this._width*this._pixelRatio,this._height*this._pixelRatio)}insertPass(e,t){this.passes.splice(t,0,e),e.setSize(this._width*this._pixelRatio,this._height*this._pixelRatio)}removePass(e){let t=this.passes.indexOf(e);t!==-1&&this.passes.splice(t,1)}isLastEnabledPass(e){for(let t=e+1;t<this.passes.length;t++)if(this.passes[t].enabled)return!1;return!0}render(e){this.timer.update(),e===void 0&&(e=this.timer.getDelta());let t=this.renderer.getRenderTarget(),n=!1;for(let s=0,r=this.passes.length;s<r;s++){let a=this.passes[s];if(a.enabled!==!1){if(a.renderToScreen=this.renderToScreen&&this.isLastEnabledPass(s),a.render(this.renderer,this.writeBuffer,this.readBuffer,e,n),a.needsSwap){if(n){let o=this.renderer.getContext(),l=this.renderer.state.buffers.stencil;l.setFunc(o.NOTEQUAL,1,4294967295),this.copyPass.render(this.renderer,this.writeBuffer,this.readBuffer,e),l.setFunc(o.EQUAL,1,4294967295)}this.swapBuffers()}qr!==void 0&&(a instanceof qr?n=!0:a instanceof xl&&(n=!1))}}this.renderer.setRenderTarget(t)}reset(e){if(e===void 0){let t=this.renderer.getSize(new Ee);this._pixelRatio=this.renderer.getPixelRatio(),this._width=t.width,this._height=t.height,e=this.renderTarget1.clone(),e.setSize(this._width*this._pixelRatio,this._height*this._pixelRatio)}this.renderTarget1.dispose(),this.renderTarget2.dispose(),this.renderTarget1=e,this.renderTarget2=e.clone(),this.writeBuffer=this.renderTarget1,this.readBuffer=this.renderTarget2}setSize(e,t){this._width=e,this._height=t;let n=this._width*this._pixelRatio,s=this._height*this._pixelRatio;this.renderTarget1.setSize(n,s),this.renderTarget2.setSize(n,s);for(let r=0;r<this.passes.length;r++)this.passes[r].setSize(n,s)}setPixelRatio(e){this._pixelRatio=e,this.setSize(this._width,this._height)}dispose(){this.renderTarget1.dispose(),this.renderTarget2.dispose(),this.copyPass.dispose()}};var yl=class extends gn{constructor(e,t,n=null,s=null,r=null){super(),this.scene=e,this.camera=t,this.overrideMaterial=n,this.clearColor=s,this.clearAlpha=r,this.clear=!0,this.clearDepth=!1,this.needsSwap=!1,this.isRenderPass=!0,this._oldClearColor=new ie}render(e,t,n){let s=e.autoClear;e.autoClear=!1;let r,a;this.overrideMaterial!==null&&(a=this.scene.overrideMaterial,this.scene.overrideMaterial=this.overrideMaterial),this.clearColor!==null&&(e.getClearColor(this._oldClearColor),e.setClearColor(this.clearColor,e.getClearAlpha())),this.clearAlpha!==null&&(r=e.getClearAlpha(),e.setClearAlpha(this.clearAlpha)),this.clearDepth==!0&&e.clearDepth(),e.setRenderTarget(this.renderToScreen?null:n),this.clear===!0&&e.clear(e.autoClearColor,e.autoClearDepth,e.autoClearStencil),e.render(this.scene,this.camera),this.clearColor!==null&&e.setClearColor(this._oldClearColor),this.clearAlpha!==null&&e.setClearAlpha(r),this.overrideMaterial!==null&&(this.scene.overrideMaterial=a),e.autoClear=s}};var v0={name:"LuminosityHighPassShader",uniforms:{tDiffuse:{value:null},luminosityThreshold:{value:1},smoothWidth:{value:1},defaultColor:{value:new ie(0)},defaultOpacity:{value:0}},vertexShader:`

		varying vec2 vUv;

		void main() {

			vUv = uv;

			gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );

		}`,fragmentShader:`

		uniform sampler2D tDiffuse;
		uniform vec3 defaultColor;
		uniform float defaultOpacity;
		uniform float luminosityThreshold;
		uniform float smoothWidth;

		varying vec2 vUv;

		void main() {

			vec4 texel = clamp( texture2D( tDiffuse, vUv ), 0.0, 65504.0 ); // clamp to the half float range to prevent NaN, negative and infinite values from propagating

			float v = luminance( texel.xyz );

			vec4 outputColor = vec4( defaultColor.rgb, defaultOpacity );

			float alpha = smoothstep( luminosityThreshold, luminosityThreshold + smoothWidth, v );

			gl_FragColor = mix( outputColor, texel, alpha );

		}`};var Ps=class i extends gn{constructor(e,t=1,n,s){super(),this.strength=t,this.radius=n,this.threshold=s,this.resolution=e!==void 0?new Ee(e.x,e.y):new Ee(256,256),this.clearColor=new ie(0,0,0),this.needsSwap=!1,this.renderTargetsHorizontal=[],this.renderTargetsVertical=[],this.nMips=5;let r=Math.round(this.resolution.x/2),a=Math.round(this.resolution.y/2);this.renderTargetBright=new Gt(r,a,{type:qt,depthBuffer:!1}),this.renderTargetBright.texture.name="UnrealBloomPass.bright",this.renderTargetBright.texture.generateMipmaps=!1;for(let h=0;h<this.nMips;h++){let d=new Gt(r,a,{type:qt,depthBuffer:!1});d.texture.name="UnrealBloomPass.h"+h,d.texture.generateMipmaps=!1,this.renderTargetsHorizontal.push(d);let u=new Gt(r,a,{type:qt,depthBuffer:!1});u.texture.name="UnrealBloomPass.v"+h,u.texture.generateMipmaps=!1,this.renderTargetsVertical.push(u),r=Math.round(r/2),a=Math.round(a/2)}let o=v0;this.highPassUniforms=li.clone(o.uniforms),this.highPassUniforms.luminosityThreshold.value=s,this.highPassUniforms.smoothWidth.value=.01,this.materialHighPassFilter=new Bt({uniforms:this.highPassUniforms,vertexShader:o.vertexShader,fragmentShader:o.fragmentShader}),this.separableBlurMaterials=[];let l=[6,10,14,18,22];r=Math.round(this.resolution.x/2),a=Math.round(this.resolution.y/2);for(let h=0;h<this.nMips;h++)this.separableBlurMaterials.push(this._getSeparableBlurMaterial(l[h])),this.separableBlurMaterials[h].uniforms.invSize.value=new Ee(1/r,1/a),r=Math.round(r/2),a=Math.round(a/2);this.compositeMaterial=this._getCompositeMaterial(this.nMips),this.compositeMaterial.uniforms.blurTexture1.value=this.renderTargetsVertical[0].texture,this.compositeMaterial.uniforms.blurTexture2.value=this.renderTargetsVertical[1].texture,this.compositeMaterial.uniforms.blurTexture3.value=this.renderTargetsVertical[2].texture,this.compositeMaterial.uniforms.blurTexture4.value=this.renderTargetsVertical[3].texture,this.compositeMaterial.uniforms.blurTexture5.value=this.renderTargetsVertical[4].texture,this.compositeMaterial.uniforms.bloomStrength.value=t,this.compositeMaterial.uniforms.bloomRadius.value=.1;let c=[1,.8,.6,.4,.2];this.compositeMaterial.uniforms.bloomFactors.value=c,this.bloomTintColors=[new O(1,1,1),new O(1,1,1),new O(1,1,1),new O(1,1,1),new O(1,1,1)],this.compositeMaterial.uniforms.bloomTintColors.value=this.bloomTintColors,this.copyUniforms=li.clone(Cs.uniforms),this.blendMaterial=new Bt({uniforms:this.copyUniforms,vertexShader:Cs.vertexShader,fragmentShader:Cs.fragmentShader,premultipliedAlpha:!0,blending:Xn,depthTest:!1,depthWrite:!1,transparent:!0}),this._oldClearColor=new ie,this._oldClearAlpha=1,this._basic=new je,this._fsQuad=new Ei(null)}dispose(){for(let e=0;e<this.renderTargetsHorizontal.length;e++)this.renderTargetsHorizontal[e].dispose();for(let e=0;e<this.renderTargetsVertical.length;e++)this.renderTargetsVertical[e].dispose();this.renderTargetBright.dispose();for(let e=0;e<this.separableBlurMaterials.length;e++)this.separableBlurMaterials[e].dispose();this.materialHighPassFilter.dispose(),this.compositeMaterial.dispose(),this.blendMaterial.dispose(),this._basic.dispose(),this._fsQuad.dispose()}setSize(e,t){let n=Math.round(e/2),s=Math.round(t/2);this.renderTargetBright.setSize(n,s);for(let r=0;r<this.nMips;r++)this.renderTargetsHorizontal[r].setSize(n,s),this.renderTargetsVertical[r].setSize(n,s),this.separableBlurMaterials[r].uniforms.invSize.value=new Ee(1/n,1/s),n=Math.round(n/2),s=Math.round(s/2)}render(e,t,n,s,r){e.getClearColor(this._oldClearColor),this._oldClearAlpha=e.getClearAlpha();let a=e.autoClear;e.autoClear=!1,e.setClearColor(this.clearColor,0),r&&e.state.buffers.stencil.setTest(!1),this.renderToScreen&&(this._fsQuad.material=this._basic,this._basic.map=n.texture,e.setRenderTarget(null),e.clear(),this._fsQuad.render(e)),this.highPassUniforms.tDiffuse.value=n.texture,this.highPassUniforms.luminosityThreshold.value=this.threshold,this._fsQuad.material=this.materialHighPassFilter,e.setRenderTarget(this.renderTargetBright),e.clear(),this._fsQuad.render(e);let o=this.renderTargetBright;for(let l=0;l<this.nMips;l++)this._fsQuad.material=this.separableBlurMaterials[l],this.separableBlurMaterials[l].uniforms.colorTexture.value=o.texture,this.separableBlurMaterials[l].uniforms.direction.value=i.BlurDirectionX,e.setRenderTarget(this.renderTargetsHorizontal[l]),e.clear(),this._fsQuad.render(e),this.separableBlurMaterials[l].uniforms.colorTexture.value=this.renderTargetsHorizontal[l].texture,this.separableBlurMaterials[l].uniforms.direction.value=i.BlurDirectionY,e.setRenderTarget(this.renderTargetsVertical[l]),e.clear(),this._fsQuad.render(e),o=this.renderTargetsVertical[l];this._fsQuad.material=this.compositeMaterial,this.compositeMaterial.uniforms.bloomStrength.value=this.strength,this.compositeMaterial.uniforms.bloomRadius.value=this.radius,this.compositeMaterial.uniforms.bloomTintColors.value=this.bloomTintColors,e.setRenderTarget(this.renderTargetsHorizontal[0]),e.clear(),this._fsQuad.render(e),this._fsQuad.material=this.blendMaterial,this.copyUniforms.tDiffuse.value=this.renderTargetsHorizontal[0].texture,r&&e.state.buffers.stencil.setTest(!0),this.renderToScreen?(e.setRenderTarget(null),this._fsQuad.render(e)):(e.setRenderTarget(n),this._fsQuad.render(e)),e.setClearColor(this._oldClearColor,this._oldClearAlpha),e.autoClear=a}_getSeparableBlurMaterial(e){let t=[],n=e/3;for(let a=0;a<e;a++)t.push(.39894*Math.exp(-.5*a*a/(n*n))/n);let s=[],r=[];for(let a=1;a<e;a+=2){let o=t[a],l=a+1<e?t[a+1]:0,c=o+l;s.push((a*o+(a+1)*l)/c),r.push(c)}return new Bt({defines:{KERNEL_PAIRS:s.length},uniforms:{colorTexture:{value:null},invSize:{value:new Ee(.5,.5)},direction:{value:new Ee(.5,.5)},centerWeight:{value:t[0]},gaussianOffsets:{value:s},gaussianWeights:{value:r}},vertexShader:`

				varying vec2 vUv;

				void main() {

					vUv = uv;
					gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );

				}`,fragmentShader:`

				#include <common>

				varying vec2 vUv;

				uniform sampler2D colorTexture;
				uniform vec2 invSize;
				uniform vec2 direction;
				uniform float centerWeight;
				uniform float gaussianOffsets[KERNEL_PAIRS];
				uniform float gaussianWeights[KERNEL_PAIRS];

				void main() {

					vec3 diffuseSum = texture2D( colorTexture, vUv ).rgb * centerWeight;

					for ( int i = 0; i < KERNEL_PAIRS; i ++ ) {

						vec2 uvOffset = direction * invSize * gaussianOffsets[ i ];
						vec3 sample1 = texture2D( colorTexture, vUv + uvOffset ).rgb;
						vec3 sample2 = texture2D( colorTexture, vUv - uvOffset ).rgb;
						diffuseSum += ( sample1 + sample2 ) * gaussianWeights[ i ];

					}

					gl_FragColor = vec4( diffuseSum, 1.0 );

				}`})}_getCompositeMaterial(e){return new Bt({defines:{NUM_MIPS:e},uniforms:{blurTexture1:{value:null},blurTexture2:{value:null},blurTexture3:{value:null},blurTexture4:{value:null},blurTexture5:{value:null},bloomStrength:{value:1},bloomFactors:{value:null},bloomTintColors:{value:null},bloomRadius:{value:0}},vertexShader:`

				varying vec2 vUv;

				void main() {

					vUv = uv;
					gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );

				}`,fragmentShader:`

				varying vec2 vUv;

				uniform sampler2D blurTexture1;
				uniform sampler2D blurTexture2;
				uniform sampler2D blurTexture3;
				uniform sampler2D blurTexture4;
				uniform sampler2D blurTexture5;
				uniform float bloomStrength;
				uniform float bloomRadius;
				uniform float bloomFactors[NUM_MIPS];
				uniform vec3 bloomTintColors[NUM_MIPS];

				float lerpBloomFactor( const in float factor ) {

					float mirrorFactor = 1.2 - factor;
					return mix( factor, mirrorFactor, bloomRadius );

				}

				void main() {

					// 3.0 for backwards compatibility with previous alpha-based intensity
					vec3 bloom = 3.0 * bloomStrength * (
						lerpBloomFactor( bloomFactors[ 0 ] ) * bloomTintColors[ 0 ] * texture2D( blurTexture1, vUv ).rgb +
						lerpBloomFactor( bloomFactors[ 1 ] ) * bloomTintColors[ 1 ] * texture2D( blurTexture2, vUv ).rgb +
						lerpBloomFactor( bloomFactors[ 2 ] ) * bloomTintColors[ 2 ] * texture2D( blurTexture3, vUv ).rgb +
						lerpBloomFactor( bloomFactors[ 3 ] ) * bloomTintColors[ 3 ] * texture2D( blurTexture4, vUv ).rgb +
						lerpBloomFactor( bloomFactors[ 4 ] ) * bloomTintColors[ 4 ] * texture2D( blurTexture5, vUv ).rgb
					);

					float bloomAlpha = max( bloom.r, max( bloom.g, bloom.b ) );
					gl_FragColor = vec4( bloom, bloomAlpha );

				}`})}};Ps.BlurDirectionX=new Ee(1,0);Ps.BlurDirectionY=new Ee(0,1);var $r={name:"OutputShader",uniforms:{tDiffuse:{value:null},toneMappingExposure:{value:1}},vertexShader:`
		precision highp float;

		uniform mat4 modelViewMatrix;
		uniform mat4 projectionMatrix;

		attribute vec3 position;
		attribute vec2 uv;

		varying vec2 vUv;

		void main() {

			vUv = uv;
			gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );

		}`,fragmentShader:`

		precision highp float;

		uniform sampler2D tDiffuse;

		#include <tonemapping_pars_fragment>
		#include <colorspace_pars_fragment>

		varying vec2 vUv;

		void main() {

			gl_FragColor = texture2D( tDiffuse, vUv );

			// tone mapping

			#ifdef LINEAR_TONE_MAPPING

				gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );

			#elif defined( REINHARD_TONE_MAPPING )

				gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );

			#elif defined( CINEON_TONE_MAPPING )

				gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );

			#elif defined( ACES_FILMIC_TONE_MAPPING )

				gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );

			#elif defined( AGX_TONE_MAPPING )

				gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );

			#elif defined( NEUTRAL_TONE_MAPPING )

				gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );

			#elif defined( CUSTOM_TONE_MAPPING )

				gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );

			#endif

			// color space

			#ifdef SRGB_TRANSFER

				gl_FragColor = sRGBTransferOETF( gl_FragColor );

			#endif

		}`};var vl=class extends gn{constructor(){super(),this.isOutputPass=!0,this.uniforms=li.clone($r.uniforms),this.material=new vs({name:$r.name,uniforms:this.uniforms,vertexShader:$r.vertexShader,fragmentShader:$r.fragmentShader}),this._fsQuad=new Ei(this.material),this._outputColorSpace=null,this._toneMapping=null}render(e,t,n){this.uniforms.tDiffuse.value=n.texture,this.uniforms.toneMappingExposure.value=e.toneMappingExposure,(this._outputColorSpace!==e.outputColorSpace||this._toneMapping!==e.toneMapping)&&(this._outputColorSpace=e.outputColorSpace,this._toneMapping=e.toneMapping,this.material.defines={},_t.getTransfer(this._outputColorSpace)===wt&&(this.material.defines.SRGB_TRANSFER=""),this._toneMapping===Ir?this.material.defines.LINEAR_TONE_MAPPING="":this._toneMapping===Lr?this.material.defines.REINHARD_TONE_MAPPING="":this._toneMapping===Nr?this.material.defines.CINEON_TONE_MAPPING="":this._toneMapping===Gi?this.material.defines.ACES_FILMIC_TONE_MAPPING="":this._toneMapping===Ur?this.material.defines.AGX_TONE_MAPPING="":this._toneMapping===Or?this.material.defines.NEUTRAL_TONE_MAPPING="":this._toneMapping===Dr&&(this.material.defines.CUSTOM_TONE_MAPPING=""),this.material.needsUpdate=!0),this.renderToScreen===!0?(e.setRenderTarget(null),this._fsQuad.render(e)):(e.setRenderTarget(t),this.clear&&e.clear(e.autoClearColor,e.autoClearDepth,e.autoClearStencil),this._fsQuad.render(e))}dispose(){this.material.dispose(),this._fsQuad.dispose()}};function M0(i,e,t){let n=new Ee;i.getSize(n);let s=i.getPixelRatio(),r=Math.max(1,Math.floor(n.x*s)),a=Math.max(1,Math.floor(n.y*s)),o=i.capabilities.maxSamples||0,l=new Gt(r,a,{type:qt,samples:Math.min(4,o)}),c=new _l(i,l);c.setPixelRatio(s),c.setSize(n.x,n.y);let h=new yl(e,t);c.addPass(h);let d=new Ps(new Ee(Math.floor(n.x*.5),Math.floor(n.y*.5)),.52,.55,.82);c.addPass(d);let u=new vl;return c.addPass(u),{composer:c,bloomPass:d,setBloom(f,m){d.strength=f,d.threshold=m},resize(f,m){let _=i.getPixelRatio();c.setPixelRatio(_),c.setSize(f,m),d.resolution.set(Math.floor(f*.5),Math.floor(m*.5))},render(){c.render()}}}function th(i){let e=i>>>0;return function(){e|=0,e=e+1831565813|0;let t=Math.imul(e^e>>>15,1|e);return t=t+Math.imul(t^t>>>7,61|t)^t,((t^t>>>14)>>>0)/4294967296}}function Yi(i,e){let t=document.createElement("canvas");return t.width=i,t.height=e,t}function Is(i){let n=Yi(512,512),s=Yi(512,512),r=Yi(512,512),a=Yi(512,512),o=n.getContext("2d"),l=s.getContext("2d"),c=r.getContext("2d"),h=a.getContext("2d"),d=th(i.seed);if(o.fillStyle=i.wallColor,o.fillRect(0,0,512,512),l.fillStyle="#000000",l.fillRect(0,0,512,512),c.fillStyle=i.wallRoughHex,c.fillRect(0,0,512,512),h.fillStyle="#909090",h.fillRect(0,0,512,512),i.ribs){o.fillStyle=i.ribColor,h.fillStyle="#c8c8c8";for(let y=0;y<512;y+=i.ribStep)o.fillRect(y,0,i.ribWidth,512),h.fillRect(y,0,i.ribWidth,512)}if(i.brick)for(let y=0;y<512;y+=8){let S=y/8%2===0?0:12;for(let v=-12;v<512;v+=24){let w=(d()-.5)*18;o.fillStyle=`rgb(${Math.round(i.brickBase[0]+w)},${Math.round(i.brickBase[1]+w*.7)},${Math.round(i.brickBase[2]+w*.5)})`,o.fillRect(v+S+1,y+1,22,6)}}let u=i.rows,f=i.cols,m=512/f,_=512/u,p=[];for(let y=0;y<u;y++)p.push(d()<i.floorOnChance?.85:.15);for(let y=0;y<u;y++){let S=y*_;o.fillStyle=i.spandrelColor,o.fillRect(0,S,512,_*i.spandrelRatio),h.fillStyle="#bcbcbc",h.fillRect(0,S,512,_*i.spandrelRatio),i.sillColor&&(o.fillStyle=i.sillColor,o.fillRect(0,S+_-4,512,3),h.fillStyle="#e0e0e0",h.fillRect(0,S+_-4,512,3));for(let v=0;v<f;v++){let w=v*m,T=m*i.padX,x=_*i.spandrelRatio,E=_*i.padBot,I=w+T,R=S+x,L=m-T*2,D=_-x-E;o.fillStyle=i.glassColor,o.fillRect(I,R,L,D),c.fillStyle=i.glassRoughHex,c.fillRect(I,R,L,D),h.fillStyle="#383838",h.fillRect(I,R,L,D);let U=p[y]*i.litProb;if(d()<U){let V=d(),J,G;V<.42?(J="#ffe5b0",G="#9e6232"):V<.78?(J="#e8f2ff",G="#6d8299"):V<.92?(J="#ffc86e",G="#804520"):(J="#a8e4ff",G="#355e7d");let z=l.createLinearGradient(0,R,0,R+D);z.addColorStop(0,J),z.addColorStop(.45,J),z.addColorStop(1,G);let q=.45+d()*.55;l.save(),l.globalAlpha=q,l.fillStyle=z,l.fillRect(I+1,R+1,L-2,D-2),d()<.32&&(l.fillStyle="#000000",l.globalAlpha=.6,l.fillRect(I+1,R+1,L-2,D*(.28+d()*.25))),L>18&&d()<.45&&(l.fillStyle="#09090d",l.globalAlpha=.45,l.fillRect(I+L*.48,R,2,D)),l.restore(),o.save(),o.globalAlpha=.25,o.fillStyle=J,o.fillRect(I+1,R+1,L-2,D-2),o.restore()}else{let V=o.createLinearGradient(0,R,0,R+D);V.addColorStop(0,i.glassReflectTop),V.addColorStop(1,i.glassColor),o.fillStyle=V,o.fillRect(I+1,R+1,L-2,D-2)}i.innerMullion&&L>14&&(o.fillStyle=i.mullionColor,o.fillRect(I+L*.5-1,R,2,D),l.fillStyle="#000000",l.fillRect(I+L*.5-1,R,2,D))}}o.fillStyle="rgba(0,0,0,0.06)";for(let y=0;y<600;y++)o.fillRect(d()*512,d()*512,2+d()*8,2+d()*6);let g=(y,S)=>{let v=new Lt(y);return v.wrapS=Jt,v.wrapT=Jt,v.anisotropy=8,S&&(v.colorSpace=yt),v};return new Le({map:g(n,!0),emissive:new ie(16777215),emissiveMap:g(s,!0),emissiveIntensity:i.emissiveScale,roughnessMap:g(r,!1),roughness:1,metalness:i.metalness,bumpMap:g(a,!1),bumpScale:i.bumpScale,envMapIntensity:i.envIntensity})}function S0(){let i=[Is({seed:101,rows:8,cols:10,wallColor:"#1d2738",spandrelColor:"#151f2e",glassColor:"#0e1928",glassReflectTop:"#243c5c",mullionColor:"#3a4960",wallRoughHex:"#555555",glassRoughHex:"#181818",padX:.08,spandrelRatio:.28,padBot:.06,litProb:.56,floorOnChance:.55,innerMullion:!0,metalness:.65,bumpScale:.08,envIntensity:1.45,emissiveScale:1.15}),Is({seed:202,rows:8,cols:12,wallColor:"#14171f",spandrelColor:"#101319",glassColor:"#0c121c",glassReflectTop:"#1f2d42",mullionColor:"#2a303d",wallRoughHex:"#4a4a4a",glassRoughHex:"#151515",padX:.14,spandrelRatio:.24,padBot:.05,litProb:.54,floorOnChance:.52,ribs:!0,ribStep:42.6,ribWidth:5,ribColor:"#232834",innerMullion:!1,metalness:.72,bumpScale:.12,envIntensity:1.35,emissiveScale:1.15}),Is({seed:303,rows:8,cols:8,wallColor:"#8d7f6e",spandrelColor:"#766959",sillColor:"#a69886",glassColor:"#161b24",glassReflectTop:"#2b3446",mullionColor:"#5c5246",wallRoughHex:"#c8c8c8",glassRoughHex:"#242424",padX:.22,spandrelRatio:.26,padBot:.12,litProb:.48,floorOnChance:.45,ribs:!0,ribStep:64,ribWidth:10,ribColor:"#9c8f7d",innerMullion:!0,metalness:.12,bumpScale:.18,envIntensity:.65,emissiveScale:1.05}),Is({seed:404,rows:10,cols:10,wallColor:"#6f6b67",spandrelColor:"#5a5652",sillColor:"#86817c",glassColor:"#151a22",glassReflectTop:"#2c3544",mullionColor:"#484542",wallRoughHex:"#d4d4d4",glassRoughHex:"#222222",padX:.16,spandrelRatio:.34,padBot:.1,litProb:.46,floorOnChance:.58,ribs:!0,ribStep:51.2,ribWidth:7,ribColor:"#7d7873",innerMullion:!1,metalness:.14,bumpScale:.2,envIntensity:.72,emissiveScale:1.08}),Is({seed:505,rows:7,cols:8,wallColor:"#5e382e",spandrelColor:"#4a2c24",sillColor:"#8d8072",glassColor:"#13161e",glassReflectTop:"#262d3c",mullionColor:"#3a2b26",wallRoughHex:"#dcdcdc",glassRoughHex:"#252525",padX:.24,spandrelRatio:.26,padBot:.14,litProb:.44,floorOnChance:.48,brick:!0,brickBase:[96,56,46],innerMullion:!0,metalness:.08,bumpScale:.22,envIntensity:.55,emissiveScale:1}),Is({seed:606,rows:10,cols:12,wallColor:"#12141a",spandrelColor:"#0c0e13",glassColor:"#0b0e14",glassReflectTop:"#1a2232",mullionColor:"#222630",wallRoughHex:"#707070",glassRoughHex:"#222222",padX:.12,spandrelRatio:.38,padBot:.08,litProb:.16,floorOnChance:.28,ribs:!0,ribStep:42.6,ribWidth:4,ribColor:"#1c202a",innerMullion:!1,metalness:.58,bumpScale:.14,envIntensity:1,emissiveScale:.65})],e=Yi(1024,256),t=Yi(1024,256),n=e.getContext("2d"),s=t.getContext("2d"),r=th(909);n.fillStyle="#181b22",n.fillRect(0,0,1024,256),s.fillStyle="#000000",s.fillRect(0,0,1024,256),n.fillStyle="#252932",n.fillRect(0,0,1024,24),n.fillRect(0,234,1024,22);let a=8,o=1024/a,l=[{top:"#ffe4b5",mid:"#8e5a2b",fascia:"#1e2840",sign:"BROADWAY CAFE",signCol:"#ffe299"},{top:"#e8f1ff",mid:"#3a5472",fascia:"#141924",sign:"FLAGSHIP",signCol:"#dceeff"},{top:"#ffdfb0",mid:"#7d4422",fascia:"#3d1018",sign:"BOX OFFICE",signCol:"#ffd866"},{top:"#f5ead6",mid:"#635140",fascia:"#182420",sign:"NYC BOOKS",signCol:"#b8ffd8"},{top:"#ffe8c2",mid:"#8a5228",fascia:"#261b12",sign:"ESPRESSO",signCol:"#ffcf70"},{top:"#dfeeff",mid:"#324864",fascia:"#161c2c",sign:"MIDTOWN",signCol:"#88d8ff"},{top:"#ffe2ad",mid:"#7a4a24",fascia:"#2c1420",sign:"THEATRE",signCol:"#ff9ec4"},{top:"#f0f5ff",mid:"#445266",fascia:"#1b1d24",sign:"DELI \u2022 NYC",signCol:"#ffe066"}];for(let g=0;g<a;g++){let y=g*o,S=l[g%l.length];n.fillStyle="#2a2e38",n.fillRect(y,0,12,256),n.fillStyle="#383d4a",n.fillRect(y+2,0,2,256),n.fillStyle=S.fascia,n.fillRect(y+12,24,o-12,36),s.fillStyle=S.fascia,s.fillRect(y+12,24,o-12,36),s.font='800 15px "Helvetica Neue", Arial, sans-serif',s.fillStyle=S.signCol,s.textAlign="center",s.textBaseline="middle",s.fillText(S.sign,y+12+(o-12)*.5,42),n.font='800 15px "Helvetica Neue", Arial, sans-serif',n.fillStyle=S.signCol,n.textAlign="center",n.textBaseline="middle",n.fillText(S.sign,y+12+(o-12)*.5,42),n.fillStyle="#11141c",n.fillRect(y+12,60,o-12,16);let v=s.createLinearGradient(0,76,0,234);v.addColorStop(0,S.top),v.addColorStop(.35,S.mid),v.addColorStop(1,"#141214"),s.save(),s.globalAlpha=.68+r()*.22,s.fillStyle=v,s.fillRect(y+16,76,o-20,158),s.restore(),n.fillStyle=v,n.fillRect(y+16,76,o-20,158),s.fillStyle="rgba(255,248,225,0.65)",s.fillRect(y+24,78,22,6),s.fillRect(y+o-42,78,22,6),n.fillStyle="rgba(10,12,18,0.52)",s.fillStyle="rgba(0,0,0,0.58)",n.fillRect(y+22,168,o-34,66),s.fillRect(y+22,168,o-34,66),n.fillStyle="#14171e",s.fillStyle="#000000";let w=y+o*.56;n.fillRect(w,76,4,158),s.fillRect(w,76,4,158),n.fillRect(y+16,118,o-20,3),s.fillRect(y+16,118,o-20,3)}let c=new Lt(e);c.wrapS=Jt,c.wrapT=dn,c.colorSpace=yt,c.anisotropy=8;let h=new Lt(t);h.wrapS=Jt,h.wrapT=dn,h.colorSpace=yt,h.anisotropy=8;let d=new Le({map:c,emissive:new ie(16777215),emissiveMap:h,emissiveIntensity:.78,roughness:.22,metalness:.35,envMapIntensity:1.35}),u=Yi(256,256),f=u.getContext("2d");f.fillStyle="#2a2c32",f.fillRect(0,0,256,256);let m=th(777);for(let g=0;g<1800;g++){let y=34+Math.floor(m()*24);f.fillStyle=`rgb(${y},${y},${y+3})`,f.fillRect(m()*256,m()*256,3,3)}let _=new Lt(u);_.wrapS=Jt,_.wrapT=Jt,_.colorSpace=yt;let p=new Le({map:_,roughness:.88,metalness:.1});return{styles:i,storefrontMat:d,roofMat:p,setWindowEmissive(g){let y=[1.15,1.15,1.05,1.08,1,.65];for(let S=0;S<i.length;S++)i[S].emissiveIntensity=y[S]*g;d.emissiveIntensity=Math.max(.22,.78*g)}}}var It={avenues:{"8th":{x:-271.7,width:16.5,oneway:-1},"7th":{x:2.8,width:16.5,oneway:1},"6th":{x:276,width:16.5,oneway:-1}},crossStreets:[{name:"W 48 ST",num:48,z:-269.6,width:10.5,oneway:1},{name:"W 47 ST",num:47,z:-191.1,width:10.5,oneway:-1},{name:"W 46 ST",num:46,z:-111.5,width:11,oneway:1},{name:"W 45 ST",num:45,z:-31.4,width:11,oneway:-1},{name:"W 44 ST",num:44,z:48.4,width:10.5,oneway:1},{name:"W 43 ST",num:43,z:128.1,width:10.5,oneway:-1},{name:"W 42 ST",num:42,z:213.5,width:18,oneway:0},{name:"W 41 ST",num:41,z:298.1,width:10.5,oneway:-1}],landmarks:{tkts:{x:-17.7,z:-171,zFront:-162.15,zBack:-180,xWestBack:-25.22,xEastBack:-10.46,xWestFront:-20.69,xEastFront:-10.25,height:4.9},fatherDuffy:{x:-15.5,z:-158.8},georgeMCohan:{x:-11,z:-124.7},neuhausHum:{x:-6.8,z:-90},recruitingStation:{x:14.7,z:105.2},nypdSubstation:{x:18.9,z:144},oneTimesSquare:{x:24.5,z:178},twoTimesSquare:{x:-21,z:-225},nasdaqCorner:{x:52.8,z:141}},subways:[[36.37,172.76],[-38.13,195.19],[-45.28,229.53],[29.37,230.82],[70.58,226.03],[-27.48,-205.67],[-13.7,-208.18],[32.69,-180.08],[18.93,236.09],[34.87,176.24]]},nh=[[42496314,0,18,4,[228.31,-292.14,200.26,-291.97,200.03,-280.05,106.28,-279.18,106.46,-338.88,153.19,-339.24,153.26,-326.41,228.16,-326.88]],[86216914,0,18,4,[213.09,228.49,225.37,228.51,229.76,228.62,258.06,228.43,258.59,289.49,212.73,289.32]],[163629929,0,18,0,[72.74,97.35,82.11,97.35,81.93,119.55,44.67,119.4,31.23,59.31,34.04,57.88,72.82,57.64]],[262198640,0,7.7,4,[-185.98,-228.66,-172.96,-228.75,-172.81,-199.72,-185.82,-199.62]],[265301782,0,17.3,4,[140.64,288.74,132.69,288.83,132.64,260.36,140.59,260.36]],[265302059,0,132,0,[170.81,288.73,140.64,288.74,140.6,271.31,143.44,271.31,143.42,259.32,148.08,259.32,148.08,257.02,155.83,257.03,155.71,228.12,170.88,228.07]],[265302123,0,57.3,0,[94.01,288.81,85.04,259.06,117.51,259.1,117.5,270.02,127.27,270.03,127.27,288.84]],[265302147,0,40,2,[188.78,289.24,170.81,288.73,170.88,228.07,189.12,228.41,189.06,240.58,188.98,242.6,189.04,255.97]],[265302168,0,67,2,[132.69,288.83,127.27,288.84,127.27,270.03,117.5,270.02,117.51,259.1,85.04,259.06,75.52,227.85,132.52,228.89]],[265320986,0,18.3,4,[-298.04,-173,-298.04,-171.49,-295.39,-171.49,-295.39,-173,-287.14,-173.01,-287.13,-165.37,-295.38,-165.37,-295.38,-166.79,-298.04,-166.79,-298.03,-165.37,-317.58,-165.35,-317.59,-171.42,-313.24,-171.42,-313.24,-172.08,-305.3,-172.08,-304.03,-172.99]],[265322695,0,18,4,[-287.23,-214.43,-317.59,-214.51,-317.56,-229.4,-287.2,-229.32]],[265322696,0,14.1,4,[-287.2,-229.32,-317.56,-229.4,-317.55,-235.29,-287.19,-235.21]],[265322701,0,11.2,4,[-287.25,-198.91,-317.62,-199.01,-317.59,-214.51,-287.23,-214.43]],[266024848,0,20.4,4,[-309.71,-84.17,-314.81,-84.16,-314.86,-100.08,-309.75,-100.09]],[266024997,0,12,4,[-286.95,-77.93,-286.93,-70.31,-308.66,-70.2,-308.68,-77.89]],[266025e3,0,19.7,4,[-286.56,-77.93,-306.78,-77.9,-306.79,-86.76,-286.58,-86.79]],[266025005,0,19.7,4,[-286.58,-86.79,-306.79,-86.76,-306.8,-89.01,-309.72,-89.01,-309.73,-93.65,-286.6,-93.68]],[266025015,0,19.5,4,[-309.73,-93.65,-309.75,-100.53,-286.5,-100.56,-286.49,-93.68]],[266033991,0,27.8,4,[-128.91,168.6,-158.71,168.53,-158.66,137.2,-128.87,137.27]],[266034046,0,18.3,4,[-79.33,168.72,-79.37,198.7,-111.3,198.62,-111.26,168.64]],[266034047,0,21.1,4,[-51.9,168.23,-51.89,198.76,-72.98,198.71,-72.94,168.28]],[266034050,0,23.6,4,[-62.24,168.28,-72.94,168.28,-72.98,198.71,-79.37,198.7,-79.33,168.72,-128.91,168.6,-128.87,137.27,-62.23,137.44,-62.3,139.76]],[266034054,0,82.7,2,[-158.71,168.53,-202.79,168.42,-202.75,137.09,-158.66,137.2]],[266034071,0,35,2,[-212.74,168.39,-134.41,168.59,-134.46,198.57,-212.82,198.37]],[266034074,0,54.4,2,[-111.26,168.64,-111.3,197.24,-128.09,197.19,-128.08,177.5,-134.42,177.54,-134.41,168.59]],[266143301,0,19.8,4,[-42.33,333.83,-50.1,333.86,-50.41,307.67,-42.47,307.69]],[266143307,0,12.7,4,[-73.75,253.92,-79.72,253.95,-79.89,227.52,-73.86,227.61]],[266143309,0,90,0,[-83.71,337.99,-109.32,338.08,-109.47,307.96,-83.82,307.84]],[266143324,0,27.8,4,[-38.37,332.63,-38.4,329.45,-12.19,329.34,-12.11,345.27,-50.04,345.42,-50.1,333.86,-42.33,333.83,-42.34,332.65]],[266143337,0,22.9,4,[-50.32,334.39,-72.81,334.51,-72.8,337.93,-83.71,337.99,-83.82,307.84,-50.41,307.67]],[266143344,0,38.2,2,[-50.04,259.53,-49.92,289.09,-69.75,289.21,-69.75,288.32,-95.7,288.49,-95.83,255.76,-79.71,255.65,-79.72,253.95,-73.75,253.92,-73.86,227.61,-58.89,227.52,-58.76,259.58]],[266143345,0,90.4,0,[-109.32,338.08,-88.05,338,-87.89,367.76,-133.74,367.36,-133.86,342.18,-130.65,342.16,-130.68,335.62,-133.9,335.63,-134.03,308.06,-109.47,307.96]],[266143355,0,77.8,0,[-42.36,329.46,-42.47,307.69,-12.31,307.58,-12.19,329.34]],[266149297,0,22.1,4,[-142.11,-230.22,-142.34,-228.87,-142.22,-204.95,-142.04,-199.32,-172.69,-199.28,-172.76,-230.18]],[266149298,0,20.7,4,[-179.85,9.04,-182.94,9.04,-182.94,13.25,-207.61,13.34,-209.6,-4.85,-206.9,-17.78,-206.9,-21.51,-179.89,-21.51]],[266149299,0,21,4,[-150.72,6.14,-150.75,-17.56,-146.64,-17.56,-146.65,-21.52,-118.6,-21.53,-117.42,-20.88,-116.37,-19.9,-116.5,-14.22,-116.34,6.12]],[266149300,0,20.9,4,[-150.71,9.04,-150.68,37.74,-151.34,38.59,-152.64,39.45,-157.01,39.5,-182.9,39.35,-182.94,9.04]],[266149301,0,20,4,[-195.8,-149.58,-226.07,-149.65,-226.03,-180.35,-195.77,-180.29]],[266149302,0,20.3,4,[-150.71,9.04,-179.85,9.04,-179.89,-21.51,-152.98,-21.52,-151.68,-20.87,-150.75,-19.51]],[266149303,0,18,4,[-180.64,-158.55,-188.08,-158.56,-188.05,-180.26,-180.61,-180.25]],[266149304,0,19.7,4,[-148.98,88.48,-172.64,88.52,-172.73,59.4,-149.06,59.36]],[266149305,0,18.6,4,[-42.07,-133.51,-68.94,-133.57,-68.93,-140.9,-43.9,-140.85]],[266149306,0,13.9,4,[-43.9,-140.85,-68.93,-140.9,-68.91,-160.54,-48.81,-160.49]],[266149307,0,14.6,4,[-48.81,-160.49,-68.91,-160.54,-68.9,-167.14,-50.46,-167.1]],[266149308,0,39.5,2,[-96.43,-150.04,-106.97,-150.07,-106.94,-180.09,-96.39,-180.06]],[266149309,0,26.6,4,[-142.1,-119.44,-165.12,-119.5,-165.08,-150.19,-142.07,-150.15]],[266149310,0,16.2,4,[-178.09,-230.18,-178.16,-258.68,-172.61,-258.69,-172.55,-230.18]],[266149311,0,19.5,4,[-178.09,-230.18,-182.93,-230.17,-183,-259.82,-178.16,-259.82]],[266149312,0,61.9,2,[-172.77,-149.53,-172.81,-119.51,-219.9,-120.16,-219.87,-124.69,-220.08,-149.61]],[266149313,0,17.2,4,[-213.6,-234.47,-220.62,-236.25,-220.63,-236.73,-220.68,-259.77,-213.65,-259.78]],[266149314,0,17.8,4,[-220.63,-236.73,-220.62,-236.25,-222.01,-236.59,-227.4,-237.78,-227.4,-241.33,-227.12,-256.31,-227.12,-259.77,-220.68,-259.77]],[266149315,0,22.9,4,[-171.68,88.52,-171.59,119.11,-195.3,119.15,-195.38,88.58]],[266149316,0,13.7,4,[-196.08,-70.89,-201.05,-70.88,-201.04,-101.91,-196.07,-101.92]],[266149317,0,18,4,[-188.09,-149.57,-195.8,-149.58,-195.77,-180.29,-188.05,-180.26]],[266149318,0,17.7,4,[-203.54,-229.02,-194.94,-229.03,-194.95,-230.13,-193.85,-229.89,-193.85,-229.17,-191.76,-227.66,-188.11,-227.66,-188.04,-199.26,-203.47,-199.25]],[266149319,0,18.9,4,[-220.7,96.32,-256.12,96.38,-256.14,88.66,-220.72,88.59]],[266149320,0,17.9,4,[-229.9,65.64,-229.88,72.95,-256.18,73.01,-256.22,57.74,-226.97,57.69,-226.94,65.64]],[266149322,0,13.1,4,[-236.85,-51.15,-257.18,-51.13,-257.17,-57.16,-236.83,-57.17]],[266149323,0,13,4,[-236.83,-57.17,-257.17,-57.16,-257.15,-62.85,-236.84,-62.85]],[266149324,0,13.2,4,[-257.15,-62.85,-257.12,-68.9,-236.82,-68.92,-236.84,-62.85]],[266149325,0,20.9,4,[-206.9,-17.78,-209.6,-4.85,-207.61,13.34,-225.74,13.4,-226.1,-9.52,-226.1,-19.45,-226.14,-20.48,-226.13,-21.48,-206.9,-21.51]],[266149326,0,21.2,4,[-142.11,-230.22,-169.38,-230.19,-169.45,-259.83,-159.98,-259.92,-142.17,-259.87]],[266149327,0,26.2,4,[-68.92,-149.99,-68.95,-119.29,-82.25,-119.21,-108.46,-119.37,-108.45,-125.3,-111.31,-125.3,-111.29,-150.07]],[266149328,0,22.6,4,[-182.94,13.25,-182.9,39.35,-225.7,39.51,-225.69,38.5,-225.71,37.38,-225.74,13.4]],[266149329,0,19.9,4,[-149.8,-39.78,-180.11,-39.66,-180.15,-67.42,-149.86,-67.42]],[266149330,0,22.3,4,[-126.05,-70.91,-161.52,-70.87,-161.6,-102.05,-133.21,-102.19,-126.24,-101.93,-126.14,-100.09]],[266149331,0,20.7,4,[-203.54,-231.92,-203.47,-200.92,-206.28,-200.91,-206.28,-199.24,-226.48,-199.22,-226.83,-205.87,-226.87,-233.88,-222.01,-232.89,-222.01,-236.59]],[266149332,0,41.1,2,[-128.91,88.45,-148.98,88.48,-149.06,57.89,-129,57.86]],[266149333,0,18,4,[-172.76,-158.53,-180.64,-158.55,-180.61,-180.25,-172.74,-180.23]],[266149334,0,21.9,4,[-116.3,37.3,-116.87,38.57,-118.75,39.45,-146.56,39.46,-146.56,36.76,-150.68,36.76,-150.72,6.14,-116.34,6.12,-116.37,32.69]],[266149336,0,24.7,4,[-172.64,88.52,-210.08,88.58,-210.17,58,-205.63,57.89,-172.73,57.94]],[266149338,0,81,2,[-75.39,69.68,-70.58,69.67,-71.18,74.67,-70.95,80.44,-72.16,86.13,-72.1,108.58,-75.28,108.58,-75.26,118.94,-171.59,119.11,-171.68,88.52,-128.91,88.45,-128.99,59.7,-113.52,59.68,-113.52,57.83,-94.77,57.8,-94.76,59.65,-75.42,59.61]],[266149341,0,23.3,4,[-226.94,65.64,-226.97,57.69,-210.17,57.67,-210.08,88.58,-256.14,88.66,-256.18,73.01,-229.88,72.95,-229.9,65.64]],[266149345,0,19.6,4,[-161.52,-70.87,-180.14,-70.87,-180.11,-39.66,-186.19,-39.6,-186.2,-70.85,-196.08,-70.89,-196.07,-101.92,-161.6,-102.05]],[266149348,0,50.7,2,[-182.97,-249.44,-191.7,-249.43,-191.68,-243.46,-182.96,-243.47,-182.93,-230.17,-193.17,-230.17,-203.54,-231.92,-213.6,-234.47,-213.65,-259.78,-183,-259.82]],[266149352,0,9.3,4,[-227.4,-241.33,-246.09,-241.26,-256.47,-241.42,-256.5,-259.73,-236.12,-259.76,-236.11,-255.71,-237.67,-255.7,-237.65,-251.08,-234.72,-251.09,-234.72,-252.95,-233.11,-252.96,-233.12,-256.31,-227.12,-256.31]],[266149355,0,18.8,4,[-226.06,-156.26,-256.7,-156.33,-256.67,-180.41,-226.03,-180.35]],[266149358,0,63.2,2,[-111.29,-150.07,-111.33,-119.38,-126.46,-119.41,-126.56,-150.22]],[266149362,0,19.5,4,[-38.41,-118.81,-68.95,-119.67,-68.94,-133.57,-42.07,-133.51]],[266149367,0,55,0,[-195.38,88.58,-195.3,119.15,-256.05,119.26,-256.12,96.38,-220.7,96.32,-220.72,88.59]],[266151911,0,12.3,4,[-29.01,-322.01,-34.52,-322.02,-34.55,-339.57,-29.04,-339.57]],[266151914,0,33.2,2,[-135,-335.05,-137.65,-335.05,-137.66,-331.9,-135,-331.89,-134.99,-311.77,-147.31,-311.77,-147.3,-312.36,-147.3,-315.9,-145.65,-315.9,-145.66,-335.06,-147.32,-335.06,-147.32,-339.3,-135,-339.3]],[266151926,0,19.2,4,[-134.97,-278.29,-143.41,-278.42,-159.16,-278.3,-159.17,-308.64,-134.98,-308.62]],[266151931,0,11.4,4,[-13.29,-322.02,-29.01,-322.01,-29.03,-333.97,-13.31,-333.98]],[266151932,0,14.5,4,[-29.03,-333.97,-29.04,-339.57,-13.32,-339.58,-13.31,-333.98]],[266151939,0,23.1,4,[-34.52,-322.02,-13.29,-322.02,-13.28,-312.56,-49.82,-312.54,-53.52,-337,-51.18,-339.56,-34.55,-339.57]],[266170535,0,21.7,4,[193.21,-40.42,185.53,-40.3,185.42,-48.89,187.02,-48.91,186.98,-51.35,185.38,-51.32,185.34,-53.96,186.95,-53.97,186.92,-56.35,185.3,-56.32,185.19,-64.87,192.86,-64.99]],[266170536,0,24.4,4,[101.7,91.38,101.76,101.1,96.98,101.13,97.04,109.31,101.81,109.29,101.87,119.06,83.54,119.17,83.47,109.25,88.08,109.22,88.03,101.81,86.79,101.1,83.42,101.12,83.35,91.48]],[266170537,0,34.3,2,[139.71,-146.78,143.56,-146.78,143.61,-119.97,126.26,-120.12,105.44,-119.95,105.39,-150.59,111.07,-150.61,111.04,-181.14,128.69,-181.16,130.42,-179.19,132.16,-179.19,132.16,-180.59,139.66,-180.6]],[266170539,0,32.7,2,[154.94,-119.97,143.61,-119.97,143.6,-125.86,144.83,-127.32,144.8,-139.42,143.58,-140.33,143.56,-146.78,154.9,-146.78,154.9,-139.31,154.09,-137.97,154.1,-128.8,154.92,-127.59]],[266170540,0,12.5,4,[185.53,-40.3,173.88,-40.13,173.54,-64.68,185.19,-64.87]],[266170541,0,21,4,[127.24,-229.68,110.43,-229.68,110.42,-240.33,112.27,-240.33,112.26,-260.08,133.67,-260.04,133.76,-259.26,133.81,-229.49]],[266170542,0,13.1,4,[111.07,-150.61,104.85,-150.59,104.82,-181.12,111.04,-181.14]],[266170544,0,51.5,2,[167.99,-40.68,150.32,-40.51,150.28,-43.73,150.14,-64.15,167.66,-64.59]],[266170545,0,46.1,2,[225.83,-57.3,221.73,-57.25,221.89,-46.5,226,-46.55,226.08,-40.82,206.88,-40.65,206.76,-49.83,211.79,-49.91,212.92,-50.87,212.84,-56.58,210.98,-58.58,206.64,-58.51,206.52,-67.13,225.68,-67.38,225.89,-58.96]],[266170552,0,49.1,2,[206.88,-40.65,193.21,-40.42,192.84,-66.92,206.52,-67.13]],[266170553,0,18.6,4,[202.49,-119.99,192.42,-119.98,192.37,-150.19,202.44,-150.19]],[266170554,0,52.6,2,[208.59,93.35,203.12,93.37,203.11,91.36,199.26,91.38,199.27,93.28,187.28,93.34,187.06,57.22,208.3,57.13,208.45,62.55]],[266170561,0,54.1,2,[187.24,87.39,165.14,87.5,164.96,57.32,187.06,57.22]],[266170563,0,6.5,4,[187.26,90.56,170.59,90.64,170.76,118.72,163.97,118.75,163.79,91.27,165.17,91.27,165.14,87.5,187.24,87.39]],[266170569,0,25,4,[162.39,-171.72,158.73,-171.71,158.74,-163.73,162.4,-163.73,162.42,-154.29,151.19,-154.28,151.15,-181.16,162.38,-181.17]],[266170570,0,35.5,2,[151.17,-174.75,149.77,-174.75,149.78,-160.05,151.18,-160.05,151.2,-153.45,139.71,-153.45,139.69,-160.25,140.82,-161.64,140.8,-174.75,139.67,-174.75,139.66,-181.16,151.15,-181.16]],[266170571,0,70.2,0,[155.17,9.05,155.2,39.23,148.56,39.24,148.55,33.63,143.15,33.64,143.15,39.24,136.91,39.23,136.88,9.05]],[266170572,0,34.1,2,[141.44,65.3,139.11,65.32,139.16,72.69,141.38,72.68,141.42,80.3,140.01,80.3,140.08,91.39,132.6,91.43,132.53,80.23,130.94,80.23,130.9,73.3,132.85,73.29,132.81,65.37,131.03,65.38,130.97,57.46,141.39,57.42]],[266170573,0,15.9,4,[126.28,-70.76,121.42,-70.7,120.97,-100.83,125.83,-100.9]],[266170575,0,15.6,4,[121.37,-74.07,116.97,-74.02,116.59,-99.69,120.98,-99.76]],[266170578,0,15.1,4,[116.97,-74.02,112.15,-73.95,111.75,-100.71,116.58,-100.77]],[266170579,0,38.2,2,[126.28,69.1,124.92,69.11,124.95,74.7,126.32,74.69,126.42,91.46,119.95,91.5,119.94,88.79,117.06,88.81,116.97,74.63,121.51,74.6,121.47,68.65,116.94,68.68,116.87,57.52,126.21,57.49]],[266170580,0,15.7,4,[112.15,-73.95,107.86,-73.89,107.45,-100.64,111.75,-100.71]],[266170581,0,45.8,2,[76.09,-307.75,76.09,-339.55,95.77,-339.54,95.78,-304.79]],[266170582,0,16,4,[107.81,-76.84,103.09,-76.77,102.74,-100.58,107.45,-100.64]],[266170583,0,51,2,[100.5,-67.45,121.68,-67.75,121.87,-40.25,100.9,-40.08]],[266170585,0,15.7,4,[103.13,-73.82,98.69,-73.77,98.29,-100.52,102.74,-100.58]],[266170587,0,13.1,4,[105.39,-150.59,105.44,-119.95,99.87,-119.95,99.83,-150.59]],[266170591,0,12.5,4,[76.09,-307.75,69.67,-308.72,69.66,-338.51,76.09,-338.51]],[266170593,0,13.1,4,[99.87,-119.95,93.37,-119.95,93.33,-150.59,99.83,-150.59]],[266170599,0,12.4,4,[114.5,9.04,98.5,9.06,98.47,-21.65,114.47,-21.65]],[266170600,0,23.1,4,[98.61,-78.68,96.3,-78.65,96.4,-72.08,89.64,-71.99,89.22,-100.39,98.29,-100.52]],[266170601,0,46.6,2,[104.85,-154.01,101.46,-154.01,101.46,-150.6,89.21,-150.59,89.21,-154.01,83.52,-154.02,83.49,-179.4,104.82,-179.4]],[266170602,0,12.9,4,[69.67,-308.72,63.27,-309.69,63.26,-338.52,69.66,-338.51]],[266170603,0,54.7,2,[93.33,-150.59,93.37,-119.95,78.66,-119.94,78.61,-150.59]],[266170604,0,134.7,0,[55.82,-278.84,55.82,-310.8,96.88,-304.63,96.93,-298.08,96.84,-292.52,96.88,-278.81]],[266170605,0,16.3,4,[101.7,91.38,89.29,91.45,89.06,57.64,101.49,57.59]],[266170606,0,18.7,4,[63.27,-309.69,52.06,-311.37,52.06,-316.41,47.94,-316.43,47.93,-339.58,63.26,-339.57]],[266170608,0,23.4,4,[78.66,-119.94,72.21,-119.94,72.15,-150.59,78.61,-150.59]],[266170609,0,40.9,2,[89.29,91.45,84.37,91.47,84.21,69.57,82.23,69.57,82.15,57.68,89.06,57.64]],[266170610,0,16.7,4,[82.41,94.69,75.04,94.72,74.79,57.71,82.15,57.68]],[266170619,0,5.1,4,[55.82,-310.8,55.82,-278.33,47.94,-278.34,47.94,-311.99]],[266170622,0,14.7,4,[47.94,-278.34,43.01,-278.35,43.02,-293.76,47.94,-293.76]],[266170624,0,16.9,4,[17.34,-119.69,17.27,-131.76,42.12,-131.95,42.19,-119.88]],[266170625,0,15,4,[43.01,-278.35,37.5,-278.35,37.5,-293.77,43.02,-293.76]],[266170628,0,15.8,4,[48.88,-94.69,17.28,-94.23,17.2,-101.71,48.79,-102.16]],[266170740,0,13.9,4,[41.66,-244.53,17.89,-244.53,17.87,-252.63,41.65,-252.63]],[266170741,0,17.7,4,[47.94,-293.76,17.2,-293.78,17.19,-301.67,47.94,-301.64]],[266170742,0,22.5,4,[47.94,-301.64,17.19,-301.67,17.19,-308.81,47.93,-308.78]],[266170751,0,23.2,4,[140.34,9.05,136.88,9.05,136.91,39.23,123.19,39.2,123.22,9.03,114.5,9.04,114.47,-21.65,139.52,-21.65,139.54,3.22,140.33,3.21]],[266170753,0,11.7,4,[131.03,65.38,132.81,65.37,132.85,73.29,130.9,73.3,130.94,80.23,132.53,80.23,132.6,91.43,126.42,91.46,126.21,57.49,130.97,57.46]],[266170755,0,30.3,4,[89.67,-70.46,100.45,-70.6,100.89,-40.82,74.61,-40.47,74.32,-48.7,74.3,-49.74,76.88,-49.78,76.81,-54.76,74.26,-54.73,74.14,-70.25,85.12,-70.4,84.66,-101.14,89.21,-101.2]],[266170757,0,35.1,2,[149.95,5.92,140.33,5.92,140.33,-.78,141.44,-1.64,141.42,-13.87,140.31,-14.84,140.31,-21.64,150.01,-21.64]],[266170758,0,29.9,4,[150.14,-64.15,150.11,-69.94,150.02,-70.46,160.75,-70.61,160.73,-72.1,157.62,-72.07,157.48,-81.41,160.59,-81.46,160.48,-88.96,156.56,-88.91,156.37,-101.39,198.46,-101.96,198.91,-72.13,188.31,-71.99,188.12,-85.12,178.59,-84.99,178.77,-72.74,185.06,-72.83,185.19,-64.87]],[266170759,0,16,4,[130.99,-70.83,126.28,-70.76,125.83,-100.9,128.35,-100.98,130.54,-100.96]],[266170760,0,16.6,4,[173.88,-40.13,168,-40.02,167.66,-64.59,173.54,-64.68]],[266170764,0,24,4,[165.17,91.27,140.08,91.39,140.01,80.3,141.42,80.3,141.38,72.68,139.16,72.69,139.11,65.32,141.44,65.3,141.39,57.42,157.69,57.25,164.96,57.32]],[266170765,0,65.8,0,[131,-70.21,130.54,-100.96,154.45,-101.29,154.91,-70.54]],[266170767,0,113,1,[192.37,-150.19,192.42,-119.98,154.94,-119.97,154.91,-135.98,157.38,-135.98,157.35,-154.29,162.42,-154.29,162.38,-181.17,202.39,-181.19,202.44,-150.19]],[266170769,0,158.5,0,[127.24,-229.68,127.27,-199.3,90.66,-199.3,90.63,-229.68]],[266170772,0,113.6,0,[53.96,-229.68,17.9,-229.69,17.89,-244.53,41.66,-244.53,41.64,-259.56,47.86,-259.56,47.86,-258.61,53.97,-258.6]],[266170782,0,33.4,2,[117.06,88.81,119.94,88.79,120.12,118.97,101.87,119.06,101.49,57.59,116.87,57.52]],[266170789,0,35.4,2,[187.28,93.34,199.27,93.28,199.26,91.38,203.11,91.36,203.12,93.37,208.59,93.35,208.68,118.53,176.63,118.62,170.76,118.72,170.59,90.64,187.26,90.56]],[266170795,0,157,5,[66.64,-229.69,66.68,-199.3,17.97,-199.38,17.9,-229.69]],[266170800,0,49.3,2,[163.22,10.88,165.34,10.88,166.89,12.12,166.89,15.16,165.32,15.15,165.32,19.19,167.35,19.19,167.34,17.74,173.5,17.74,173.5,19.19,174.96,19.19,174.96,11.07,176.56,11.07,176.56,9.06,183.67,9.07,183.67,11.07,185.51,11.07,185.52,17.65,184.61,18.14,184.62,29.77,185.54,30.73,185.54,39.25,155.2,39.23,155.19,30.63,156.3,29.76,156.28,18.88,155.18,18.33,155.17,10.7,156.83,10.7,156.83,9.05,163.22,9.05]],[266170806,0,53.9,2,[37.5,-278.35,17.2,-278.37,17.2,-293.78,37.5,-293.77]],[266170811,0,10,4,[41.65,-252.63,17.87,-252.63,17.87,-260.08,41.65,-260.08,41.64,-259.56]],[266170821,0,68.5,0,[47.93,-308.78,17.19,-308.81,17.18,-339.62,47.93,-339.58]],[266170833,0,6.1,4,[316.53,141.25,316.52,140.09,322.83,140.04,322.88,149.44,316.58,149.48,316.57,148.71,314.8,148.71,314.8,149.41,303.17,149.45,303.13,140.25,315.15,140.21,315.15,141.26]],[266170835,0,19.2,4,[219.26,8.83,219.38,39.33,185.54,39.25,185.51,11.07,185.54,9.07]],[266170839,0,28,4,[98.5,9.06,87.85,9.08,87.9,34.22,87.83,37.02,87.83,39.25,36.57,39.05,29.84,29.42,20.81,-22.75,98.47,-21.65]],[266170843,0,57.3,0,[72.15,-150.59,72.21,-119.94,42.19,-119.88,42.12,-131.95,17.27,-131.76,17.06,-150.57,22.42,-150.49]],[277956176,0,123,0,[132.52,228.89,155.71,228.12,155.83,257.03,148.08,257.02,148.08,259.32,143.42,259.32,143.42,260.26,140.59,260.36,132.64,260.36]],[591988931,0,4.5,4,[-66.29,227.56,-65.52,222.15,-59.82,222.15,-58.89,227.52]],[591988933,0,4.5,4,[-98.45,227.67,-98.49,222.27,-85.67,222.17,-85.64,227.57]],[591988942,0,4.5,4,[-140.63,227.88,-140.55,227.15,-138.22,225.53,-132.65,225.41,-130.12,226.71,-130.13,227.81]],[591988945,0,4.5,4,[-170.49,228.09,-171.02,228.08,-170.97,223.21,-167.97,223.23,-168.02,228.1]],[591988947,0,4.5,4,[-155.89,227.99,-155.86,222.72,-140.63,222.44,-140.55,227.15,-140.63,227.88]],[635639732,0,128,0,[53.97,-260.11,101.76,-260.19,101.74,-229.68,53.96,-229.68]],[796338420,0,24,4,[-38.17,-135.39,-37.27,-131.89,-39.58,-131.3,-40.49,-134.79]],[819626511,0,24,4,[-134.46,198.57,-134.42,177.54,-128.08,177.5,-128.09,198.58]],[1117866975,0,24,4,[37.45,100.3,38.36,104.37,36.41,104.81,35.5,100.74]],[1117866997,0,3,4,[-12.57,99.93,-7.73,99.9,-7.67,112.22,-12.51,112.25]],[1117866998,0,24,4,[-3.92,65.64,-3.9,69.6,-6.06,69.61,-6.08,65.66]],[1122816861,0,24,4,[84.21,269.61,85.3,273.35,82.72,274.11,81.63,270.37]],[1240348353,0,325.1,1,[-257.12,-68.9,-257.07,-101.82,-201.04,-101.91,-201.08,-40.36,-257.21,-40.27,-257.18,-51.13,-236.85,-51.15,-236.82,-68.92]],[1499401838,0,24,4,[109.65,-125.16,113.4,-125.04,113.13,-121.94,109.4,-122.18]],[1499401839,0,24,4,[135.94,-125.94,139.7,-125.81,139.41,-122.72,135.69,-122.97]],[109285744,0,110.6,5,[17.15,198.99,18.15,179.72,30.82,178.82,36.23,199.18]],[109285746,0,80,5,[18.15,179.72,18.31,156.38,24.98,156.44,30.82,178.82]],[112604448,0,156,0,[222.32,25.86,221.86,-5.72,225.6,-10.65,248.08,-10.73,252.28,-7.38,252.62,22,252.55,27.14,248.35,30.77,225.47,31.07]],[137573494,0,218,0,[44.77,230.83,60.75,289,19.2,289.06,20.45,285.64,44.22,232.53]],[146109247,0,60,0,[162.94,-210.83,152.49,-210.58,133.83,-210.52,133.85,-245.62,162.82,-246.01]],[146109259,0,181.8,0,[240.91,-209.53,162.95,-209.09,162.81,-248.78,240.78,-249.21]],[162003410,0,168,0,[254,107.61,236.45,107.53,208.67,107.85,208.47,68.04,254.14,68.36]],[162003412,0,40,0,[244.37,62.32,244.28,68.35,254.14,68.36,254,107.61,236.45,107.53,236.46,112.74,208.69,112.96,208.45,62.55]],[163465864,0,40,2,[133.82,-223.49,133.83,-210.52,152.49,-210.58,152.41,-200.57,127.27,-200.48,127.31,-223.55]],[163465867,0,40,2,[198.87,-259.5,198.88,-248.97,162.81,-248.78,162.82,-246.01,133.85,-245.62,133.76,-259.26]],[163480139,0,15,4,[-246.09,-241.26,-227.4,-241.33,-227.4,-237.25,-226.88,-237.25,-226.83,-205.87,-226.48,-199.22,-256.53,-199.01,-256.47,-241.42]],[258619232,0,48,0,[-69.73,-179.47,-69.67,-170.42,-69.86,-150.51,-95.75,-150.71,-95.57,-170.62,-95.63,-179.82]],[258619242,6,15,0,[-226.59,-124.62,-226.55,-120.25,-256.44,-119.95,-256.55,-124.22]],[258619244,0,151,0,[-229.58,-153.74,-229.36,-126.49,-250.52,-126.28,-250.74,-153.51]],[258619245,0,18,5,[-14.55,-199.2,-26.11,-199.24,-26.86,-209.16,-13.97,-210.8]],[258619248,0,7,1,[-219.98,-142.25,-219.87,-124.69,-226.59,-124.62,-226.73,-142.19]],[258619249,0,94.5,0,[-33.98,-250.21,-15.76,-252.52,-10.57,-211.23,-28.79,-208.91]],[258619251,0,18,5,[-28.79,-208.91,-30.18,-215.45,-41.05,-259.87,-13.06,-259.86,-10.57,-211.23,-15.76,-252.52,-33.98,-250.21]],[258619253,0,118,0,[-253.75,-156.29,-229.65,-156.23,-229.58,-153.74,-252.33,-153.5,-252.16,-132.91,-253.45,-132.91]],[258619254,0,133,0,[-250.74,-153.51,-250.52,-126.28,-229.36,-126.49,-229.3,-124.57,-252.11,-124.31,-252.33,-153.5]],[258619255,0,87.5,0,[-172.74,-180.23,-106.94,-180.09,-106.97,-150.07,-126.56,-150.22,-165.08,-150.19,-172.77,-150.11]],[258646145,208,216,1,[-51.98,-.6,-52.12,26.75,-60.73,26.72,-60.6,41.14,-65.88,35.77,-94.13,35.7,-94.21,26.59,-108.15,26.54,-102.94,21.45,-102.8,-6.9,-94.51,-6.87,-94.63,-19.63,-90.51,-15.7,-61.1,-15.61,-61.02,-6.75,-45.56,-6.69]],[258646146,0,32,1,[-60.6,41.14,-65.47,41.1,-65.88,35.77,-53.89,35.81,-53.9,38.99,-48.51,39,-48.45,26.76,-45.76,26.78,-52.1,23.34,-51.93,-13.16,-49.95,-13.15,-49.92,-18.78,-61.08,-18.81,-61.05,-21.11,-59.06,-21.75,-22.31,-21.89,-22.31,-20.89,-43.97,-15.91,-44.16,32.15,-21.94,38.82,-18.13,38.97,-18,40.27]],[258646147,0,205,1,[-106.24,34.74,-103,34.76,-102.8,-6.9,-105.89,-6.91,-105.83,-18.34,-100.88,-18.33,-100.89,-15.73,-61.1,-15.61,-61.08,-18.81,-49.92,-18.78,-49.95,-13.15,-51.93,-13.16,-52.12,26.75,-48.45,26.76,-48.51,39,-53.9,38.99,-53.89,35.81,-94.13,35.7,-94.15,39.7,-106.26,39.67]],[258646148,0,3.7,0,[15.33,150.47,15.2,137.62,22.64,137.53,22.77,150.38]],[258646149,0,25,1,[-22.01,33.54,-22.31,-21.89,-18.98,-10.86,-13.22,-12.23,-12.89,35.28]],[258646150,0,216,1,[-60.73,26.72,-94.21,26.59,-94.51,-6.87,-61.02,-6.75]],[258646151,0,29,1,[-44.16,32.15,-43.97,-15.91,-26.66,-19.88,-26.46,18.35,-32.95,18.8,-33.13,35.47]],[258646153,0,27,1,[-21.94,38.82,-33.13,35.47,-32.95,18.8,-26.46,18.35,-26.66,-19.88,-22.31,-20.89]],[258646154,0,227,1,[-63.12,26.72,-63.04,17.41,-45.76,26.78]],[258646155,0,227,1,[-92.24,2.31,-109.14,-7,-105.89,-6.91,-92.14,-6.86]],[258646156,0,227,1,[-84.97,24.47,-94.1,41.5,-94.15,39.7,-94.13,35.7,-94.23,24.46]],[258648409,0,25,0,[225.6,-10.65,197.23,-9.83,197.23,-12.73,197.25,-13.28,197.24,-16.25,202.37,-16.51,253.38,-17.56,255.23,-16.85,256.44,-15.57,257.25,-13.72,257.48,-11.12,257.53,19.05,256.65,20.69,254.52,21.88,252.62,22,252.28,-7.38,248.08,-10.73]],[258648410,156,162,3,[244.35,.98,244.62,19.73,242.76,21.66,224.03,21.74,222.18,19.71,221.92,1.15,223.9,-.79,242.23,-.96]],[259051438,0,120,0,[66.27,181.52,66.74,143.66,102.57,144.04,102.54,146.92,69.65,146.57,69.22,181.55]],[259051439,0,200,0,[68.95,188.62,69.22,181.55,69.65,146.57,102.54,146.92,125.21,146.8,125.2,197.47,75.78,197.44,74.08,197.11,72.63,196.39,71.3,195.09,70.31,193.89,69.64,192.33,69.02,190.64]],[259051440,0,220,0,[120.55,156.42,120.51,187.34,120.26,188.98,119.51,190.45,118.54,191.47,117.65,192.21,116.29,193.04,114.83,193.54,77.07,193.58,75.49,193.1,74.14,192.15,73.27,191.05,72.67,190.07,72.04,188.6,71.76,187.09,71.79,156.09,72.14,154.47,72.98,153.05,74.01,152.09,74.94,151.4,76.19,150.63,77.92,150.08,115.06,150.08,116.67,150.52,118.03,151.43,118.93,152.51,119.56,153.48,120.23,154.92]],[259051441,0,245,0,[85.57,160.83,107.42,160.88,107.3,181.74,85.48,181.67]],[259051447,0,252,0,[96.76,162.82,105.06,171.28,96.29,179.86,87.99,171.38]],[259051449,200,225,0,[85.48,181.67,69.22,181.55,69.48,160.79,85.57,160.83]],[259051450,0,80,0,[63.71,174.58,64.16,140.93,94.63,141.24,94.6,143.95,66.73,143.68,66.36,174.6]],[259051452,200,225,0,[107.42,160.88,85.57,160.83,85.63,146.74,102.54,146.92,107.47,146.87]],[259051453,200,225,0,[125.28,160.95,125.16,181.81,107.3,181.74,107.42,160.88]],[259051455,200,225,0,[107.3,181.74,107.24,197.48,85.41,197.46,85.48,181.67]],[259051457,0,160,0,[128.22,162.47,128.28,199.5,103.72,200.27,92.42,200.27,92.43,197.5,125.2,197.47,125.27,162.47]],[259054245,0,35,0,[57.45,136.04,128.18,137.98,128.22,162.47,125.27,162.47,125.21,146.8,102.54,146.92,102.57,144.04,94.6,143.95,94.63,141.24,64.16,140.93,63.84,140.27,62.9,138.93,61.93,137.97,60.45,136.96,58.96,136.35]],[259054246,0,10,0,[57.33,137.21,58.61,137.47,59.89,138,61.18,138.87,62.01,139.69,62.81,140.83,63.43,142.3,63.73,144.29,63.61,145.66,63.03,147.46,62.43,148.47,61.17,149.87,58.81,151.23,56.13,151.58,54.42,151.28,53.43,150.9,52.95,150.65,52.12,150.1,51.27,149.34,50.42,148.26,49.64,146.61,49.33,145.19,49.3,143.95,49.68,142,50.47,140.42,51.74,138.97,52.72,138.24,54.15,137.55,55.83,137.19]],[259054247,10,40,0,[57.45,136.04,58.96,136.35,60.45,136.96,61.93,137.97,62.9,138.93,63.84,140.27,64.16,140.93,64.02,148.06,63.39,149.16,61.92,150.79,59.18,152.35,56.11,152.76,54.12,152.4,52.97,151.97,52.32,151.64,51.41,151.03,50.41,150.13,49.42,148.89,48.52,146.99,48.16,145.31,48.13,143.87,48.57,141.62,49.5,139.77,50.41,138.71,50.93,138.12,52.12,137.23,53.77,136.45,55.71,136.02]],[259054248,0,35,0,[49.42,148.89,50.41,150.13,51.41,151.03,52.32,151.64,52.97,151.97,54.12,152.4,56.11,152.76,59.18,152.35,61.92,150.79,63.39,149.16,64.02,148.06,63.71,174.58,66.36,174.6,66.27,181.52,69.22,181.55,68.95,188.62,69.02,190.64,69.64,192.33,70.31,193.89,71.3,195.09,72.63,196.39,74.08,197.11,75.78,197.44,92.43,197.5,92.42,200.27,103.72,200.27,103.71,201.02,85.23,200.96,76.11,200.32,70.47,199.69,66.96,198.65,64.94,197.42,63.08,195.37,61.95,193.34,59.5,187.36,48.52,146.99]],[259064343,0,188,1,[31.74,-73.14,45.78,-73.27,45.9,-57.25,31.87,-57.1]],[259064344,0,155,1,[74.04,-82.05,74.32,-48.7,36.92,-48.32,36.85,-57.15,45.9,-57.25,45.78,-73.27,36.64,-73.18,36.57,-81.67]],[259064345,0,20,1,[48.88,-94.69,48.81,-100.65,84.66,-101.14,84.82,-94.29,41.41,-94.43,41.32,-81.71,36.57,-81.67,36.64,-73.18,31.74,-73.14,31.76,-69.39,27.15,-65.54,31.83,-61.25,31.87,-57.1,36.85,-57.15,36.92,-48.32,74.32,-48.7,74.61,-40.47,18.05,-39.63,17.28,-94.23]],[259064346,0,168,1,[31.83,-61.25,27.15,-65.54,31.76,-69.39]],[259064347,155,168,1,[45.17,-48.4,36.92,-48.32,36.85,-57.15,45.09,-57.24]],[259064348,155,168,1,[45.27,-81.76,45.33,-73.27,36.64,-73.18,36.57,-81.67]],[259064349,168,223,1,[27.15,-65.54,31.76,-69.39,39.44,-69.47,39.51,-61.32,31.83,-61.25]],[259064350,0,132,1,[41.32,-81.71,41.41,-94.43,84.82,-94.29,85.12,-70.4,74.14,-70.25,74.04,-82.05]],[259064351,155,178,1,[45.33,-73.27,45.27,-81.76,74.04,-82.05,74.32,-48.7,45.17,-48.4,45.09,-57.24,45.9,-57.25,45.78,-73.27]],[259065976,0,178,0,[-95.57,-170.62,-69.67,-170.42,-69.86,-150.51,-95.75,-150.71]],[259068328,0,12,4,[225.2,237.53,213.04,237.45,213.09,228.49,225.37,228.51]],[259899653,122,132,0,[-92.12,-259.82,-92.3,-204.89,-142.22,-204.95,-142.34,-228.87,-142.11,-230.22,-142.17,-259.87]],[259899654,0,189,0,[-107.33,-210.03,-107.35,-204.91,-127.23,-204.93,-127.21,-210.06,-137.24,-210.07,-137.21,-221.22,-142.31,-221.23,-142.34,-228.87,-142.11,-230.22,-142.22,-243.53,-137.13,-243.53,-137.1,-254.69,-127.07,-254.69,-127.05,-259.86,-107.17,-259.84,-107.19,-254.67,-97.26,-254.66,-97.3,-243.48,-92.17,-243.47,-92.25,-221.17,-97.36,-221.17,-97.4,-210.03]],[259899655,0,175,0,[-92.17,-243.47,-97.3,-243.48,-97.36,-221.17,-92.25,-221.17,-92.28,-210.02,-97.4,-210.03,-97.42,-204.9,-107.35,-204.91,-107.33,-210.03,-127.21,-210.06,-127.23,-204.93,-137.25,-204.94,-137.24,-210.07,-142.25,-210.07,-142.31,-221.23,-137.21,-221.22,-137.13,-243.53,-142.22,-243.53,-142.19,-254.7,-137.1,-254.69,-137.08,-259.87,-127.05,-259.86,-127.07,-254.69,-107.19,-254.67,-107.17,-259.84,-97.24,-259.83,-97.26,-254.66,-92.14,-254.65]],[259899656,0,122,0,[-137.25,-204.94,-142.22,-204.95,-142.25,-210.07,-137.24,-210.07]],[259899657,0,209,0,[-107.3,-221.19,-107.33,-210.03,-127.21,-210.06,-127.18,-221.21]],[259899658,0,209,0,[-107.22,-243.49,-127.11,-243.51,-127.07,-254.69,-107.19,-254.67]],[259899659,0,219,0,[-109.71,-241.03,-109.76,-223.66,-124.69,-223.67,-124.64,-241.03]],[259899660,0,122,0,[-97.26,-254.66,-97.24,-259.83,-92.12,-259.82,-92.14,-254.65]],[259899661,0,209,0,[-107.22,-243.49,-107.3,-221.19,-127.18,-221.21,-127.11,-243.51]],[259899662,0,209,0,[-137.21,-221.22,-137.13,-243.53,-127.11,-243.51,-127.18,-221.21]],[259899663,0,122,0,[-137.1,-254.69,-142.19,-254.7,-142.17,-259.87,-137.08,-259.87]],[259899664,0,122,0,[-92.28,-210.02,-92.3,-204.89,-97.42,-204.9,-97.4,-210.03]],[259899665,0,209,0,[-97.3,-243.48,-97.36,-221.17,-107.3,-221.19,-107.22,-243.49]],[259903122,0,20,0,[-64.98,-204.2,-64.82,-208.91,-62.94,-208.93,-73.45,-252.23,-75.48,-252.38,-75.7,-256.29,-69.23,-256.24,-69.31,-251.35,-68.23,-251.59,-58.74,-208.51,-59.82,-208.62,-60.09,-204.04]],[259903123,0,60,0,[-92.14,-253.07,-84.45,-253.04,-83.07,-250.05,-81.27,-245.84,-79.83,-241.45,-78.96,-237.16,-78.47,-231.25,-78.89,-224.66,-79.55,-220.44,-80.49,-216.85,-81.83,-213.49,-83.58,-209.94,-92.28,-210.02]],[259903124,0,40,0,[-92.28,-210.02,-83.58,-209.94,-81.83,-213.49,-80.49,-216.85,-79.55,-220.44,-78.89,-224.66,-78.47,-231.25,-78.96,-237.16,-79.83,-241.45,-81.27,-245.84,-83.07,-250.05,-84.45,-253.04,-92.14,-253.07,-92.13,-256.41,-75.7,-256.29,-75.48,-252.38,-73.45,-252.23,-62.94,-208.93,-64.82,-208.91,-64.98,-204.2,-92.3,-204.89]],[259903125,0,20,0,[-92.13,-256.41,-92.12,-259.82,-75.72,-259.88,-75.7,-256.29]],[259903126,0,20,0,[-65.05,-199.84,-142.04,-199.32,-142.22,-204.95,-92.3,-204.89,-64.98,-204.2]],[260071341,0,177,0,[214.88,-176.44,214.89,-176.91,258.33,-176.54,258.31,-176.08,258.77,-176.06,258.21,-123.61,257.77,-123.62,257.75,-123.16,214.32,-123.53,214.34,-123.98,213.88,-124,214.45,-176.46]],[260127143,0,121,0,[-196.28,-298.76,-196.27,-308.58,-180.17,-308.59,-180.18,-298.76,-159.21,-298.79,-159.23,-282.46,-216.96,-282.38,-216.95,-298.73]],[260127148,121,124,0,[-203.52,-282.39,-203.52,-296.17,-172.59,-296.23,-172.59,-282.45]],[260153998,0,85,2,[186.08,165.29,186.56,140.5,257.48,141.72,256.99,166.51]],[260156296,0,201,0,[20.45,285.64,20.72,232.58,33.32,232.48,44.22,232.53]],[260156298,208,221,0,[44.61,233.75,59.6,288.16,20.51,288.11]],[260165953,0,40,0,[33.29,230.78,44.77,230.83,44.22,232.53,33.32,232.48]],[260165955,0,185,0,[20.72,232.58,20.45,285.64,19.2,289.06,18.9,230.95,33.29,230.78,33.32,232.48]],[260183839,0,48,0,[66.95,70.73,72.44,70.7,72.47,86.19,66.98,86.21]],[260183841,0,125.6,0,[47.06,70.82,66.95,70.73,66.98,86.21,72.47,86.19,72.5,103.47,67.68,103.49,67.69,110.31,47.14,110.4]],[260282083,0,25,4,[-206.7,326.19,-206.71,317.98,-207.26,317.9,-207.36,315.8,-207.23,308.92,-135.03,309.1,-134.96,310.41,-134.03,310.4,-133.74,367.36,-207.35,367.76,-207.45,361.5,-206.77,361.58,-206.78,348.32,-185.14,348.42,-185.04,326.32]],[261748055,0,40,3,[-36.02,-83.23,-33.63,-83.07,-31.81,-82.76,-30.21,-82.22,-28.35,-81.19,-26.51,-79.83,-25.04,-78.13,-23.84,-76.04,-23.14,-73.95,-22.82,-71.46,-22.94,-69.55,-23.39,-67.55,-24.54,-65.05,-25.95,-63.05,-26.82,-62.28,-28.2,-61.21,-29.97,-60.25,-31.76,-59.62,-33.65,-59.29,-38.29,-59.3,-38.52,-83.18]],[261748056,80,110,3,[-56.87,-86.74,-56.6,-54.91,-65.61,-54.82,-65.87,-86.65]],[261748057,130,157,3,[-56.87,-86.74,-56.6,-54.91,-65.61,-54.82,-65.87,-86.65]],[261748058,0,35,3,[-37.41,-100.63,-34.39,-100.33,-31.34,-86.84,-37.26,-86.94]],[261748059,0,35,3,[-24.09,-54.83,-21.21,-42.08,-29.93,-42.15,-30.04,-54.85]],[261748060,80,107,3,[-47.77,-86.93,-47.46,-54.91,-56.6,-54.91,-56.87,-86.74]],[261748061,0,165,3,[-111.7,-56.55,-119.48,-56.42,-119.66,-70.42,-111.59,-70.44]],[261748062,0,67,3,[-47.46,-54.91,-56.6,-54.91,-56.87,-86.74,-47.77,-86.93]],[261748063,0,175,3,[-89.58,-79.44,-89.1,-79.75,-88.39,-80.15,-87.51,-80.56,-86.87,-80.81,-85.76,-81.11,-84.67,-81.31,-83.56,-81.4,-82.77,-81.39,-81.52,-81.27,-79.92,-80.89,-78.81,-80.47,-77.66,-79.89,-76.57,-79.15,-75.32,-78.05,-74.44,-77.05,-73.68,-75.9,-73.1,-74.78,-72.68,-73.66,-72.29,-71.96,-72.17,-70.47,-72.23,-69.17,-72.44,-67.85,-72.89,-66.36,-73.53,-64.97,-74.26,-63.82,-75.1,-62.79,-76.16,-61.79,-77,-61.14,-77.96,-60.56,-79.34,-59.92,-80.17,-59.63,-80.95,-59.44,-82.09,-59.25,-83.24,-59.18,-84.44,-59.24,-85.64,-59.43,-86.57,-59.68,-87.71,-60.1,-88.36,-60.4,-89.25,-60.9,-90.32,-61.67,-91.41,-62.69,-91.97,-63.33,-92.83,-64.56,-93.62,-66.17,-94.1,-67.69,-94.33,-68.98,-94.41,-70.27,-94.32,-71.65,-94,-73.22,-93.55,-74.55,-92.92,-75.83,-91.78,-77.44,-90.85,-78.43]],[261748064,0,67,3,[-38.55,-86.93,-38.23,-54.89,-47.46,-54.91,-47.77,-86.93]],[261748065,0,163,3,[-101.32,-86.29,-101.12,-54.47,-111.72,-54.39,-111.46,-86.19]],[261748066,0,130,3,[-65.89,-88.67,-65.61,-54.82,-65.66,-52.86,-101.11,-52.55,-101.34,-88.36]],[261748067,130,170,3,[-101.34,-88.36,-65.89,-88.67,-65.61,-54.82,-65.66,-52.86,-101.11,-52.55]],[261748068,0,160,3,[-37.41,-100.63,-37.26,-86.94,-120.49,-86.09,-120.6,-100.17]],[261748069,0,160,3,[-30.04,-54.85,-29.93,-42.15,-29.95,-40.41,-137.32,-39.92,-137.34,-54.09]],[265320250,0,17,4,[-287.03,39.48,-317.01,39.51,-317.07,9.34,-287.08,9.32]],[265320254,0,12.2,4,[-314.05,9.34,-314.08,1.31,-317.24,1.31,-317.28,-21.45,-287.14,-21.48,-287.08,9.32]],[265321006,0,22,4,[-316.24,-172.98,-317.59,-174.11,-317.6,-180.34,-287.15,-180.36,-287.14,-173.01]],[266143358,0,85,2,[-104.26,288.44,-179.47,288.92,-179.62,257.39,-190.35,257.44,-191.48,228.18,-171.02,228.08,-170.49,228.09,-168.02,228.1,-166.81,228.07,-107.43,227.65,-104.64,227.72]],[266151930,0,85,0,[-13.22,-280.28,-44.95,-280.27,-49.82,-312.54,-13.28,-312.56]],[266814988,0,146,3,[-93.69,-294.99,-93.47,-285.26,-93.58,-284.5,-93.94,-283.59,-94.48,-282.58,-95.19,-281.84,-96.06,-281.27,-97.3,-280.69,-104.95,-280.57,-105.05,-294.92]],[266814989,0,146,3,[-106.34,-309.14,-106.8,-326.75,-99.15,-326.96,-97.89,-326.45,-97,-325.92,-96.26,-325.2,-95.68,-324.22,-95.28,-323.32,-95.14,-322.57,-95.02,-309.09]],[266814990,0,137,0,[-106.63,-319.92,-91.28,-320.01,-90.62,-291.11,-105.02,-290.71,-104.97,-283.7,-110.09,-283.67,-110.03,-314.99,-135.1,-314.46,-134.91,-324.65,-125.12,-324.96,-125.04,-333.81,-101.96,-333.74,-101.82,-326.89,-106.8,-326.75]],[266814991,0,13,4,[-84.44,-331.18,-85.24,-332.54,-86.23,-333.41,-87.4,-333.95,-94.53,-333.9,-101.96,-333.74,-125.04,-333.81,-125.04,-333.21,-130.65,-333.22,-131.4,-333.08,-132.29,-332.69,-133.28,-332.1,-134,-331.36,-134.53,-330.47,-135.05,-329.21,-135,-331.89,-135,-339.3,-84.91,-339.27,-83.51,-329]],[266814995,0,40,2,[-101.96,-333.74,-94.53,-333.9,-92.81,-333.39,-91.44,-332.63,-90.06,-331.34,-89.01,-329.87,-88.1,-328.18,-87.74,-325.73,-87.41,-290.03,-88.1,-286.16,-89.61,-283.87,-91.84,-281.85,-94.03,-280.97,-97.3,-280.69,-96.06,-281.27,-95.19,-281.84,-94.48,-282.58,-93.94,-283.59,-93.58,-284.5,-93.47,-285.26,-93.6,-291.02,-90.62,-291.11,-91.28,-320.01,-95.12,-319.98,-95.14,-322.57,-95.28,-323.32,-95.68,-324.22,-96.26,-325.2,-97,-325.92,-97.89,-326.45,-99.15,-326.96,-101.82,-326.89]],[266814996,0,25,4,[-94.53,-333.9,-87.4,-333.95,-86.23,-333.41,-85.24,-332.54,-84.44,-331.18,-83.51,-329,-77.7,-284.21,-78.09,-282.86,-78.73,-281.6,-79.14,-281.03,-80.1,-280.01,-80.56,-281.98,-82.41,-279.15,-116.53,-281.13,-134.97,-278.29,-134.99,-311.77,-135.1,-314.46,-110.03,-314.99,-110.09,-283.67,-104.97,-283.7,-104.95,-280.57,-97.3,-280.69,-94.03,-280.97,-91.84,-281.85,-89.61,-283.87,-88.1,-286.16,-87.41,-290.03,-87.74,-325.73,-88.1,-328.18,-89.01,-329.87,-90.06,-331.34,-91.44,-332.63,-92.81,-333.39]],[266814997,0,141,3,[-95.1,-317.68,-93.66,-317.61,-93.2,-294.95,-93.69,-294.99,-105.05,-294.92,-106.41,-294.88,-106.84,-309.2,-106.34,-309.14,-95.02,-309.09]],[279687416,0,262,0,[194.61,181.25,238.22,192.78,181.92,191.81]],[279687418,0,279,0,[251.58,193.01,238.22,192.78,251.83,166.89,252.1,166.42]],[279687419,0,240,0,[252.1,166.42,251.83,166.89,238.22,192.78,194.61,181.25,196.19,165.93,196.23,165.46]],[279687420,0,257,0,[196.23,165.46,196.19,165.93,194.61,181.25,181.92,191.81,182.44,165.23]],[279691503,0,239,0,[257.48,141.72,245.08,151.37,199.05,142.33,199.17,140.72]],[279691506,0,250,0,[186.56,140.5,199.17,140.72,186.28,164.9,186.08,165.29]],[279691507,0,236,0,[199.05,142.33,245.08,151.37,247.89,165.84,186.28,164.9,199.17,140.72]],[279691508,0,250,0,[186.08,165.29,186.28,164.9,247.89,165.84,247.99,166.35]],[279691511,0,245,0,[257.48,141.72,256.99,166.51,247.99,166.35,245.08,151.37]],[279722318,0,40,2,[123.33,-326.22,123.47,-291.48,200.26,-291.97,200.03,-280.05,106.28,-279.18,106.46,-338.88,153.19,-339.24,153.26,-326.41]],[281836497,0,6,0,[234.35,62.38,234.33,57.84,261.86,57.64,261.94,75.33,254.07,75.38,254.14,68.36,244.28,68.35,244.37,62.32]],[281836498,0,6,0,[254.05,99.82,261.99,99.99,262.09,118.62,229.87,118.83,229.84,112.82,236.46,112.74,236.45,107.53,254,107.61]],[281838686,30,35,0,[308.69,102.17,308.78,110.31,299.55,110.43,299.47,102.28]],[283473321,0,164,1,[-227.4,-241.33,-227.4,-237.25,-226.88,-237.25,-226.83,-205.87,-243.93,-205.81,-247.82,-206.81,-247.87,-233.1,-246.08,-233.1,-246.09,-241.26]],[283473323,0,168,0,[-241.08,-232,-233.3,-232.15,-232.95,-211.41,-240.73,-211.26]],[283473324,0,122,1,[-227.25,-201.37,-245.67,-201.34,-245.74,-206.27,-243.93,-205.81,-227.39,-205.87]],[287695681,0,89,0,[-235.83,-.96,-235.86,18.29,-254.15,18.24,-254.15,16.33,-256.18,16.33,-256.13,1.08,-254.1,1.08,-254.1,-.83]],[287695684,0,84,2,[-226.11,-17.41,-226.1,-9.52,-244.22,-9.48,-244.21,-.94,-225.96,-.98,-225.74,13.4,-225.73,18.27,-244.14,18.32,-244.14,27.05,-225.72,27.01,-225.7,35.32,-235.9,35.28,-235.9,36.38,-235.91,36.92,-248.85,36.95,-248.87,36.49,-248.86,35.52,-252.16,35.47,-252.18,-17.65,-248.96,-17.6,-248.96,-18.57,-248.95,-18.99,-236.26,-19.02,-236.25,-18.49,-236.27,-17.45]],[287695687,0,81,0,[-235.9,36.38,-235.9,35.28,-225.7,35.32,-225.7,36.41]],[287695688,0,69,2,[-248.85,38.65,-235.91,38.62,-235.91,39.47,-248.85,39.5]],[287695689,0,75,0,[-226.1,-19.45,-226.11,-18.45,-236.25,-18.49,-236.25,-19.49]],[287695690,0,81,2,[-226.11,-18.45,-226.11,-17.41,-236.27,-17.45,-236.25,-18.49]],[287695691,0,69,0,[-226.14,-20.48,-226.1,-19.45,-236.25,-19.49,-236.27,-20.53]],[287695692,0,63,2,[-255.25,-.83,-256.13,-.83,-256.19,-19.64,-255.25,-19.61]],[287695693,0,63,0,[-236.27,-20.53,-236.26,-21.52,-226.13,-21.48,-226.14,-20.48]],[287695694,0,69,2,[-248.95,-20.65,-248.95,-21.49,-236.26,-21.52,-236.26,-20.68]],[287695695,0,63,0,[-255.25,18.24,-255.24,37.39,-256.18,37.36,-256.18,18.25]],[287695696,0,94,2,[-242.4,.73,-242.44,15.73,-255.31,15.72,-255.28,.73]],[287695698,0,75,2,[-235.91,37.35,-235.91,36.92,-235.9,36.38,-225.7,36.41,-225.71,37.38]],[287695700,0,69,2,[-225.71,37.38,-225.69,38.5,-235.9,38.46,-235.91,37.77,-235.91,37.35]],[287695702,0,63,2,[-225.69,38.5,-225.7,39.51,-235.91,39.47,-235.91,38.62]],[287695703,0,81,0,[-252.17,-.86,-253.18,-.85,-253.18,-18.62,-248.96,-18.57,-248.96,-17.6,-252.18,-17.65]],[287695704,0,75,2,[-236.26,-19.85,-248.94,-19.81,-248.95,-20.65,-236.26,-20.68]],[287695705,0,81,0,[-252.17,18.26,-252.16,35.47,-248.86,35.52,-248.87,36.49,-253.17,36.45,-253.16,18.25]],[287695706,0,75,2,[-248.85,37.8,-235.91,37.77,-235.91,38.62,-248.85,38.65]],[287695708,0,81,2,[-236.25,-19.49,-236.26,-19.02,-248.95,-18.99,-248.94,-19.81,-236.26,-19.85]],[287695709,0,81,0,[-248.86,37.45,-248.85,36.95,-235.91,36.92,-235.91,37.77,-248.85,37.8]],[287695711,0,75,0,[-253.16,18.25,-253.17,36.45,-248.87,36.49,-248.85,36.95,-248.86,37.45,-254.17,37.41,-254.15,18.24]],[287695712,0,75,2,[-253.18,-.85,-254.1,-.83,-254.18,-19.58,-248.96,-19.54,-248.95,-18.99,-248.96,-18.57,-253.18,-18.62]],[287695714,0,69,2,[-255.25,-.83,-255.25,-20.55,-248.96,-20.52,-248.96,-19.54,-254.18,-19.58,-254.18,-.83]],[287695715,0,69,0,[-254.17,37.41,-248.86,37.45,-248.85,37.8,-248.86,38.44,-255.25,38.4,-255.25,18.24,-254.15,18.24]],[288283793,0,202,0,[225.56,-80.39,252.74,-80.86,254.48,-79.17,254.73,-62.78,253.04,-61.03,225.85,-60.57,225.55,-77.09]],[288283794,0,194,1,[225.56,-80.39,225.59,-81.87,226.7,-81.89,226.65,-85.14,230.13,-85.19,230.1,-87.06,250.52,-87.41,250.54,-85.4,252.67,-85.44,252.74,-80.86]],[288283795,0,194,0,[253.04,-61.03,253.08,-56.37,250.93,-56.34,250.98,-54.33,230.56,-53.93,230.53,-55.8,227.05,-55.73,227,-58.98,225.89,-58.96,225.85,-60.57]],[288283796,0,30,4,[226.01,-45.39,255.65,-45.61,255.5,-50.36,258.68,-50.39,258.62,-91.96,254.86,-92.07,254.88,-96.35,201.72,-95.83,201.71,-97.82,260.8,-98.62,261.61,-43.79,226.04,-43.31]],[288283797,0,170,1,[225.59,-81.87,225.51,-87,227.16,-87.03,227.08,-92.21,229.94,-92.26,229.93,-93.66,250.42,-94.01,250.48,-89.66,230.06,-89.31,230.13,-85.19,226.65,-85.14,226.7,-81.89]],[288283798,0,170,0,[227,-58.98,227.05,-55.73,230.53,-55.8,230.6,-51.69,251,-52.15,251.09,-47.8,230.59,-47.4,230.57,-48.81,227.71,-48.69,227.62,-53.94,225.97,-53.91,225.83,-57.3,225.89,-58.96]],[288283799,0,130,0,[201.72,-95.83,254.88,-96.35,254.86,-92.07,258.62,-91.96,258.68,-50.39,255.5,-50.36,255.65,-45.61,226.01,-45.39,225.97,-53.91,227.62,-53.94,227.71,-48.69,230.57,-48.81,230.59,-47.4,251.09,-47.8,251.05,-49.42,253.49,-49.47,256.01,-51.66,255.91,-56.37,256.82,-56.33,256.47,-85.4,255.45,-85.4,255.46,-90.25,252.88,-92.35,250.44,-92.38,250.42,-94.01,229.93,-93.66,229.94,-92.26,227.08,-92.21,227.16,-87.03,225.51,-87,225.59,-81.87,225.56,-80.39,225.55,-77.09,202.01,-76.77]],[288283801,0,182,0,[230.1,-87.06,230.06,-89.31,250.48,-89.66,250.52,-87.41]],[288283802,0,182,0,[250.98,-54.33,251,-52.15,230.6,-51.69,230.56,-53.93]],[288283804,0,211,0,[254.56,-74.29,254.65,-67.67,251.5,-64.34,228.35,-63.94,228.15,-77.09,251.3,-77.49]],[288283805,0,170,0,[255.91,-56.37,256.01,-51.66,253.49,-49.47,251.05,-49.42,250.98,-54.33,250.93,-56.34,253.08,-56.37]],[288283809,0,170,1,[256.61,-67.72,256.82,-56.33,255.91,-56.37,253.08,-56.37,253.04,-61.03,254.73,-62.78,254.65,-67.67]],[288287951,0,35,0,[221.86,-5.72,222.03,8.77,219.26,8.83,197.23,9.04,197.23,-9.83,225.6,-10.65]],[288287952,45,130,0,[197.23,-12.73,197.23,9.04,186.24,9.07,186.23,-12.71]],[288287953,0,130,0,[184.5,1.9,163.24,1.9,163.24,3.9,149.96,3.9,149.99,-12.71,186.23,-12.71,186.24,9.07,184.49,9.07,184.51,7.23]],[288287954,130,137,3,[149.99,-12.71,197.23,-12.73,197.23,9.04,184.49,9.07,184.51,7.23,184.5,3.89,149.96,3.9]],[288287955,0,13,4,[149.94,9.05,149.99,-17.8,184.46,-17.92,184.42,-13.31,186.2,-13.31,186.23,-12.71,186.25,7.23,184.51,7.23,184.49,9.07]],[288287957,13,45,0,[150,-15.05,149.99,-17.8,184.46,-17.92,184.43,-15.14]],[288287958,11,13,3,[195.42,7.23,195.42,9.05,186.24,9.07,186.25,7.23]],[288287959,26,28,3,[186.24,9.07,186.25,7.23,195.42,7.23,195.42,9.05]],[288287961,19,21,3,[186.24,9.07,186.25,7.23,195.42,7.23,195.42,9.05]],[288287962,19,21,3,[195.48,-15.11,195.48,-13.27,186.2,-13.31,186.2,-15.14]],[288287963,0,130,3,[163.24,3.9,163.24,1.9,184.5,1.9,184.5,3.89]],[288287964,33,35,3,[195.48,-15.11,195.48,-13.27,186.2,-13.31,186.2,-15.14]],[288287966,41,43,3,[195.42,7.23,195.42,9.05,186.24,9.07,186.25,7.23]],[288287967,26,28,3,[195.48,-15.11,195.48,-13.27,186.2,-13.31,186.2,-15.14]],[288287969,11,13,3,[195.48,-15.11,195.48,-13.27,186.2,-13.31,186.2,-15.14]],[288287971,33,35,3,[186.24,9.07,186.25,7.23,195.42,7.23,195.42,9.05]],[288287972,41,43,3,[186.2,-15.14,195.48,-15.11,195.48,-13.27,186.2,-13.31]],[288287974,45,97,0,[149.99,-12.71,150,-15.05,197.25,-15.11,197.25,-13.28,197.23,-12.73]],[288290180,0,45,0,[89.36,34.25,89.3,35.4,118.61,35.41,118.61,34.21,123.2,34.2,123.19,37.03,87.83,37.02,87.9,34.22]],[288290181,0,142,0,[112.98,12.97,123.22,12.95,123.2,34.2,89.36,34.25,89.36,26.21,93.11,26.21,93.12,18.79,97.37,18.79,97.38,9.06,112.99,9.05]],[288290183,0,20,4,[87.83,37.02,98.31,37.02,98.33,39.23,87.83,39.25]],[288290184,0,130,0,[118.61,34.21,118.61,35.41,94.34,35.4,94.34,34.24]],[288290185,0,30,4,[98.33,39.23,98.31,37.02,123.19,37.03,123.19,39.2]],[288290186,0,20,4,[112.98,12.97,112.99,9.05,123.22,9.03,123.22,12.95]],[288290187,0,20,4,[87.9,21.74,87.85,9.08,97.38,9.06,97.37,18.79,93.12,18.79,93.11,21.73]],[288290188,0,100,0,[93.11,26.21,89.36,26.21,89.36,34.25,87.9,34.22,87.9,21.74,93.11,21.73]],[288290189,0,147,0,[118.47,18.79,118.44,30.62,93.09,30.61,93.12,18.79]],[288298857,40,97,2,[-18.53,71.89,-18.45,107.24,-28.36,107.28,-28.44,75.03,-28.45,74.47,-28.45,71.93]],[288298858,40,80,2,[-31.79,111.56,-18.44,111.5,-18.54,66.7,-38.93,66.8,-38.9,74.97,-41.89,74.98,-41.92,64.03,-17.87,63.92,-17.75,113.82,-34.01,113.88,-34.03,103.47,-31.81,103.46]],[288298860,40,85,2,[-28.41,88.68,-32.81,88.69,-32.83,81.64,-28.43,81.61]],[288298861,40,119,2,[-28.04,81.75,-18.86,81.71,-18.82,97.44,-28,97.48]],[288298862,40,108,2,[-28.04,81.75,-28.05,76.95,-18.68,76.9,-18.67,81.71]],[288298863,40,108,2,[-18.61,102.24,-27.99,102.28,-28,97.48,-18.61,97.44]],[288298864,40,88,2,[-28.44,75.03,-38.9,74.97,-38.93,66.8,-18.54,66.7,-18.53,71.89,-28.45,71.93,-28.45,74.47]],[288298865,40,100,2,[-18.53,74.43,-18.68,76.9,-28.05,76.95,-28.44,76.92,-28.44,75.03,-28.45,74.47]],[288298866,40,74,2,[-41.92,64.03,-41.92,61.79,-16.01,61.67,-15.88,115.56,-33.99,115.64,-34.01,113.88,-17.75,113.82,-17.87,63.92]],[288298867,40,65,2,[-41.92,61.79,-41.93,59.79,-14.18,59.67,-14.04,117.27,-34,117.36,-33.99,115.64,-15.88,115.56,-16.01,61.67]],[288298868,40,100,2,[-18.46,102.25,-18.46,104.72,-28.38,104.77,-28.38,102.28]],[288298869,40,88,2,[-28.36,107.28,-18.45,107.24,-18.44,111.5,-31.79,111.56,-31.81,103.46,-28.38,103.45]],[288298870,0,59,2,[-14.04,117.27,-14.18,59.67,-41.93,59.79,-41.93,57.79,-12.69,57.66,-12.51,118.84,-33.99,118.87,-34,117.36]],[288429090,0,14,4,[-303.82,-10.32,-296.99,-10.32,-297,-8.11,-303.82,-8.11]],[288429093,0,20.4,4,[-293.47,9.32,-293.49,24.04,-297.95,24.05,-297.95,26.56,-302.07,26.56,-302.07,24.26,-311.81,24.27,-311.79,9.34]],[288429918,0,15,0,[-229.3,-124.57,-229.36,-126.49,-229.58,-153.74,-229.65,-156.23,-226.06,-156.26,-226.07,-149.65,-220.08,-149.61,-219.98,-142.25,-226.73,-142.19,-226.59,-124.62]],[288429924,0,15,0,[-256.55,-124.22,-256.7,-156.33,-253.75,-156.29,-253.45,-132.91,-252.16,-132.91,-252.11,-124.31]],[288433526,21,24.9,4,[-306.68,-180.34,-306.79,-172.98,-316.24,-172.98,-317.59,-174.11,-317.6,-180.34]],[289891868,0,158,0,[149.65,-47.04,149.64,-45.92,122.43,-45.69,122.43,-46.77]],[289891873,0,72,0,[149.65,-43.74,122.45,-43.48,122.44,-44.59,149.66,-44.82]],[289891878,0,167,3,[121.82,-46.77,121.71,-63.89,122.29,-63.89,122.43,-46.77]],[289891883,0,167,3,[149.65,-47.04,149.49,-64.14,150.14,-64.15,150.28,-47.05]],[289891892,0,115,0,[149.64,-45.92,149.66,-44.82,122.44,-44.59,122.43,-45.69]],[289891895,0,167,0,[149.65,-47.04,122.43,-46.77,122.29,-63.89,149.49,-64.14]],[289891898,0,10,0,[150.32,-40.51,121.87,-40.25,121.85,-43.47,149.65,-43.74,150.28,-43.73]],[289975864,0,142,5,[41.36,-164.92,26.38,-164.91,26.39,-167.37,26.6,-167.98,27.12,-168.55,27.81,-169.11,28.72,-169.62,76.09,-169.72,76.11,-160.6,41.36,-160.45]],[289975865,0,24,5,[80.29,-181.13,80.33,-154.01,55.28,-154,55.29,-150.58,41.33,-150.56,41.36,-156.6,76.13,-156.76,76.09,-169.72,76.04,-172.95,65.94,-172.96,66.05,-181.12]],[289975866,0,18,5,[80.29,-181.13,80.33,-154.01,55.28,-154,55.29,-150.58,41.33,-150.56,41.36,-156.6,76.13,-156.76,76.09,-169.72,76.04,-172.95,37.96,-172.97,37.86,-181.12]],[289975867,20,35,5,[20.45,-150.52,16.18,-180.46,29.98,-182.55,30.64,-181.11,31.84,-176.73,37.92,-176.77,37.96,-172.97,27.12,-172.99,25.94,-172.74,24.92,-172.26,24.04,-171.54,23.32,-170.46,22.88,-169.08,22.94,-164.92,22.44,-164.91,22.42,-150.49]],[289975868,0,136,5,[28.72,-169.62,27.81,-169.11,27.12,-168.55,26.6,-167.98,26.39,-167.37,26.38,-164.91,22.94,-164.92,22.88,-169.08,23.32,-170.46,24.04,-171.54,24.92,-172.26,25.94,-172.74,27.12,-172.99,76.04,-172.95,76.09,-169.72]],[289975871,0,20,5,[27.12,-172.99,25.94,-172.74,24.92,-172.26,24.04,-171.54,23.32,-170.46,22.88,-169.08,22.94,-164.92,22.44,-164.91,22.42,-150.49,17.63,-150.56,17.59,-170.23,17.42,-171.81,17.5,-173.4,17.65,-174.18,18.11,-175.71,18.44,-176.43,19.27,-177.79,20.31,-179,20.9,-179.54,21.52,-180.02,22.9,-180.83,24.38,-181.4,25.94,-181.72,26.74,-181.78,28.33,-181.71,29.11,-181.57,30.64,-181.11,37.86,-181.12,37.96,-172.97]],[289975873,0,136,5,[76.11,-160.6,76.13,-156.76,41.36,-156.6,41.36,-160.45]],[289975875,18,28,5,[37.96,-172.97,37.86,-181.12,66.05,-181.12,65.94,-172.96]],[289975876,0,146,5,[22.94,-164.92,41.36,-164.92,41.33,-150.56,22.42,-150.49,22.44,-164.91]],[289976677,0,84,0,[-41.95,-311.01,-16.7,-310.84,-16.35,-291.05,-23.1,-291.08,-23.12,-288.01,-29.89,-287.41,-34.66,-287.98,-38.75,-289.01,-43.75,-291.17,-41.63,-304.27]],[289976678,0,66,0,[-43.61,-292.02,-44.61,-310.98,-41.95,-311.01,-41.63,-304.27]],[289976679,0,66,0,[-23.1,-291.08,-16.35,-291.05,-16.37,-287.97,-23.12,-288.01]],[289976680,0,92.6,2,[-26.26,-306,-26.25,-296.5,-33.94,-296.48,-33.94,-305.99]],[289976681,84,88,0,[-41.95,-311.01,-16.7,-310.84,-16.59,-304.16,-26.25,-304.21,-26.26,-306,-33.94,-305.99,-33.95,-304.24,-41.63,-304.27]],[289976682,0,66,0,[-23.12,-288.01,-23.2,-282.01,-37.18,-282.21,-37.09,-287.37,-41.52,-287.65,-41.34,-290.13,-38.75,-289.01,-34.66,-287.98,-29.89,-287.41]],[291927532,0,15,0,[221.07,192.49,251.58,193.01,252.1,166.42,256.99,166.51,257.48,141.72,238.47,141.4,238.44,138.16,259.08,138.2,258.71,199.32,221.06,199.37]],[291927536,0,30,0,[128.18,137.98,238.44,138.16,238.47,141.4,186.56,140.5,186.08,165.29,182.44,165.23,181.92,191.81,221.07,192.49,221.06,199.37,128.28,199.5]],[292998636,0,55,2,[-253.01,168.04,-215.81,168.05,-215.8,157.6,-212.72,157.6,-212.8,192.87,-255.6,192.87,-255.51,156.35,-252.99,156.35]],[292998639,0,161.7,0,[-252.94,137.05,-230.2,137.05,-230.27,168.05,-253.01,168.04]],[292998640,0,150,0,[-230.2,137.05,-215.75,137.06,-215.81,168.05,-230.27,168.05]],[293001885,92,103.9,0,[-98.61,235.04,-98.59,229.27,-85.45,229.29,-85.48,235.05,-80.75,235.06,-80.81,248.81,-85.53,248.8,-85.56,254.7,-98.7,254.68,-98.67,248.77,-103.57,248.75,-103.51,235.03]],[293001891,0,82,0,[-104.64,227.72,-79.89,227.52,-79.71,255.65,-95.83,255.76,-104.47,255.6]],[293001895,82,92,0,[-99.61,234.05,-99.64,227.68,-84.52,227.56,-84.47,234.06,-79.85,234.05,-79.76,249.81,-84.54,249.8,-84.56,255.69,-95.83,255.76,-99.7,255.68,-99.68,249.76,-104.5,249.74,-104.6,234.03]],[293002941,0,60,0,[-104.47,255.6,-95.83,255.76,-95.7,288.49,-104.26,288.44]],[293007945,128,130,1,[-171.22,256.3,-133.59,256.25,-133.53,257.71,-133.54,271.2,-133.61,272.5,-145.73,272.52,-145.75,274.77,-155.31,274.78,-155.3,272.65,-171.24,272.55,-171.29,269.97,-171.26,257.67]],[293007948,0,128,1,[-169.6,254.39,-169.61,253.38,-155.2,253.36,-155.19,254.37,-121.11,254.33,-121.13,274.73,-155.31,274.78,-155.31,275.82,-169.73,275.84,-169.73,274.79,-173.43,274.8,-173.41,254.4]],[293007951,128,140,1,[-154.22,259.9,-154.26,269.16,-170.15,269.14,-170.12,259.87]],[293007956,128,145,0,[-155.23,260.89,-155.25,268.16,-169.15,268.14,-169.13,260.87]],[293007957,0,131,1,[-121.12,259.77,-117.55,259.76,-117.55,269.25,-121.12,269.26]],[293007958,128,136,0,[-146.82,258.93,-144,258.92,-144.02,269.99,-146.83,269.99]],[293007959,128,133,0,[-140.24,257.71,-133.53,257.71,-133.54,271.2,-140.25,271.21]],[293007962,128,136,0,[-171.26,258.89,-146.82,258.93,-146.83,269.99,-171.29,269.97]],[293007963,128,133,1,[-140.24,257.71,-140.25,271.21,-171.27,271.24,-171.29,269.97,-171.26,257.67]],[293007964,0,70,2,[-173.44,285.33,-173.43,274.8,-169.73,274.79,-169.73,275.84,-155.31,275.82,-155.31,274.78,-121.13,274.73,-121.13,285.27]],[293012848,6,30,0,[-18.44,227.87,-17.39,227.58,-16.39,227.58,-15.32,227.88,-14.46,228.39,-13.72,229.18,-13.24,230.11,-13.02,231.17,-13.09,232.22,-13.43,233.17,-14.08,234.09,-14.83,234.71,-15.85,235.15,-16.91,235.3,-17.95,235.16,-18.89,234.75,-19.74,234.06,-20.34,233.22,-20.7,232.21,-20.77,231.17,-20.56,230.15,-19.94,229.05,-19.34,228.42]],[293012849,0,100,0,[-17.17,256.08,-16.95,235.16,-13.95,235.11,-13.89,256.18]],[293012850,0,163,0,[-33.05,229.09,-16.91,229.05,-16.89,230.52,-32.83,232.3]],[293012851,0,15,0,[-16.95,235.16,-16.89,230.52,-13.96,230.11,-13.95,235.11]],[293012852,0,100,0,[-17.17,256.08,-13.89,256.18,-13.79,289.05,-40.09,289.35,-40.09,287.76,-17.47,284.72]],[293012853,0,175.5,0,[-32.83,232.3,-16.89,230.52,-17.47,284.72,-40.09,287.76,-40.2,233.29]],[293012854,0,166.5,0,[-40.09,287.76,-49.92,289.09,-50.04,259.53,-49.66,234.83,-49.67,229.68,-33.05,229.09,-32.83,232.3,-40.2,233.29]],[293012908,0,145,0,[-50.04,259.53,-54.44,259.56,-56.87,234.84,-49.66,234.83]],[302414139,0,55,4,[-304.47,-54.02,-297.91,-54.05,-297.89,-47.52,-304.45,-47.48]],[302414140,0,10,4,[-306.27,-54.03,-317.21,-53.97,-317.25,-70.16,-306.31,-70.21]],[302414142,0,45.7,4,[-317.17,-39.91,-317.21,-53.97,-306.27,-54.03,-306.31,-70.21,-286.93,-70.31,-286.85,-40.06]],[303732289,0,67,0,[298.06,32.3,305.92,32.33,305.9,36.42,313.63,36.45,313.61,39.16,292.3,39.07,292.45,16.95,298.15,16.97]],[303732295,0,75,0,[298.15,16.97,330.43,16.82,330.48,36.33,305.9,36.42,305.92,32.33,298.06,32.3]],[311451315,0,40,2,[-75.28,108.58,-72.1,108.58,-72.16,86.13,-70.95,80.44,-71.18,74.67,-70.58,69.67,-75.39,69.68,-75.43,57.77,-41.93,57.79,-41.89,74.98,-28.44,75.03,-28.43,81.61,-32.83,81.64,-32.81,88.69,-28.41,88.68,-28.37,103.51,-31.81,103.46,-34.03,103.47,-33.99,115.64,-34,117.36,-33.99,118.87,-75.26,118.94]],[315279362,0,69,4,[71.92,335.09,69.07,335.89,62.55,313.03,23.31,313.28,23.56,343.56,20.53,343.58,20.28,310.3,64.82,310.02]],[315279363,0,93,4,[26.01,315.93,60.53,315.72,66.43,336.62,63.39,337.47,58.16,318.86,29.17,319.04,29.26,333.77,28.05,334.83,28.04,343.54,26.24,343.55]],[315279364,0,83,4,[69.07,335.89,66.43,336.62,60.53,315.72,26.01,315.93,26.24,343.55,24.68,343.57,23.56,343.56,23.31,313.28,62.55,313.03]],[315279365,0,125,4,[37.02,325.66,37.03,324.91,46.62,324.92,46.62,325.73,54.8,325.73,55.21,327.2,56.14,326.97,58.72,336.04,57.74,336.3,58.43,338.84,50.43,341.06,48.32,337.52,39.82,337.34,39.82,334.83,36.43,334.86,35.77,334.82,35.78,333.32,34.87,333.31,34.89,327.31,35.82,327.31,35.81,325.66]],[315279366,0,107,4,[60.64,338.22,55.86,321.4,31.76,321.38,31.94,341,36.48,341.08,36.5,343.48,28.04,343.54,28.05,334.83,29.26,333.77,29.17,319.04,58.16,318.86,63.39,337.47]],[315279367,0,116,4,[36.48,341.08,31.94,341,31.76,321.38,55.86,321.4,60.64,338.22,58.43,338.84,57.74,336.3,58.72,336.04,56.14,326.97,55.21,327.2,54.8,325.73,46.62,325.73,46.62,324.92,37.03,324.91,37.02,325.66,35.81,325.66,35.82,327.31,34.89,327.31,34.87,333.31,35.78,333.32,35.77,334.82,36.43,334.86]],[315279368,107,113,4,[36.54,321.39,37.71,318.99,46.06,318.94,47.34,321.39]],[315279369,107,113,4,[31.9,336.29,29.83,334.79,29.75,326.97,31.8,325.83]],[315279371,83,90,4,[26.24,343.55,24.68,343.57,24.6,330.96,26.13,330.96]],[315279373,87,90,4,[47.7,313.12,47.66,315.8,36.17,315.86,36.21,313.2]],[315279375,83,87,4,[54.25,313.08,54.26,315.76,29.46,315.91,29.48,313.23]],[315279376,0,59,4,[73.86,334.56,71.92,335.09,64.82,310.02,20.28,310.3,20.53,343.58,18.53,343.6,18.27,308.31,66.33,308.01]],[371104953,0,85.2,0,[-299.61,-148.27,-311.63,-148.24,-311.63,-129.51,-334.34,-129.45,-334.34,-147.51,-314.75,-147.56,-314.75,-165.33,-296.74,-165.37,-296.74,-145.75,-299.61,-145.75]],[458687283,0,5,4,[-296.74,-165.37,-287.13,-165.37,-287.03,-146.69,-296.74,-146.66]],[458687284,0,98.8,0,[-299.6,-126.71,-311.62,-126.68,-311.63,-148.24,-299.61,-148.27]],[458687285,0,25,4,[-299.6,-126.71,-299.61,-145.75,-296.74,-145.75,-296.74,-146.66,-287.03,-146.69,-286.96,-119.9,-300.75,-119.79,-300.68,-126.71]],[477837456,0,15,0,[219.36,26.01,219.26,8.83,222.03,8.77,222.32,25.86]],[591988938,0,19.2,4,[-104.61,232.24,-112.02,232.34,-112.07,227.71,-107.43,227.65,-104.64,227.72]],[1107985929,0,227,1,[-61,-5.07,-69.26,-5.12,-61.05,-21.11,-61.1,-15.61]],[1317983504,0,84.7,4,[-142.07,-150.15,-126.56,-150.22,-126.48,-127.21,-142.1,-127.06]],[1549214950,0,88,0,[-62.24,168.28,-62.3,139.76,-51.97,139.69,-51.9,168.23]],[1549214951,0,95.3,0,[-15.46,137.55,-12.45,140.7,-12.38,155.33,-13.39,155.34,-13.44,145.52,-19.65,145.56,-19.64,146.18,-20.37,146.19,-20.39,139.45,-45.27,139.62,-45.28,137.75]],[1549214952,0,25.8,0,[-45.27,139.62,-57.3,139.74,-57.31,137.84,-45.28,137.75]],[1549214953,132,169.2,0,[-30.17,183.87,-30.12,177.18,-13.17,180.91,-8.79,181.77,-8.78,184.3,-11.63,184.19]],[1549214955,0,37.5,0,[-34.66,195.23,-26.54,195.08,-26.17,195.29,-20.74,198.47,-18.88,194.47,-17.28,190.06,-15.94,185.46,-15.19,182.34,-14.64,179.24,-13.79,180.05,-13.17,180.91,-12.5,182.03,-12,183.12,-11.63,184.19,-11.36,185.44,-11.27,187.19,-11.46,188.64,-11.81,190.02,-12.38,191.31,-13.16,192.7,-14.19,194.05,-15.38,195.41,-16.54,196.55,-18.39,197.96,-20.28,198.94,-21.93,199.5,-23.31,199.78,-24.94,199.81,-26.71,199.64,-28.48,199.21,-30.12,198.57,-31.76,197.75,-33.3,196.58]],[1549214956,134,153,0,[-19.65,145.56,-13.44,145.52,-13.39,155.34,-13.64,170.71,-13.91,174.68,-14.2,176.91,-15.19,182.34,-15.94,185.46,-17.28,190.06,-18.88,194.47,-20.74,198.47,-26.17,195.29,-24.7,192.34,-23.36,189.04,-21.74,184.53,-20.96,181.22,-20.17,177.35,-19.88,174.82,-19.64,146.18]],[1549214957,0,142.3,0,[-19.64,146.18,-19.81,172.28,-19.88,174.82,-20.17,177.35,-20.96,181.22,-21.74,184.53,-23.36,189.04,-24.7,192.34,-26.17,195.29,-49.48,181.7,-47.99,179.11,-46.88,176.43,-46.02,173.13,-45.63,169.6,-45.85,146.36]],[1549214958,0,134,0,[-13.39,155.34,-13.64,170.71,-13.91,174.68,-14.2,176.91,-15.19,182.34,-15.94,185.46,-17.28,190.06,-18.88,194.47,-20.74,198.47,-26.17,195.29,-26.54,195.08,-34.66,195.23,-47.51,195.1,-47.51,194.41,-47.98,194.63,-48.51,193.61,-48.92,192.59,-49.27,191.28,-49.98,187.96,-50.82,183.1,-51.5,178.55,-51.9,175.31,-51.97,139.69,-20.39,139.45,-20.37,146.19,-19.64,146.18,-19.65,145.56,-13.44,145.52]],[1549214959,0,121.5,0,[-51.5,178.55,-50.82,183.1,-49.98,187.96,-49.27,191.28,-48.92,192.59,-48.51,193.61,-47.98,194.63,-47.51,194.41,-47.51,195.1,-51.88,195.05,-51.9,175.31]]],ih=[[106.3,228.3,-339.2,-279.2,[228.3,-292.1,200.3,-292,200,-280.1,106.3,-279.2,106.5,-338.9,153.2,-339.2,153.3,-326.4,228.2,-326.9]],[212.7,258.6,228.4,289.5,[213.1,228.5,225.4,228.5,229.8,228.6,258.1,228.4,258.6,289.5,212.7,289.3]],[31.2,82.1,57.6,119.5,[72.7,97.3,82.1,97.3,81.9,119.5,44.7,119.4,31.2,59.3,34,57.9,72.8,57.6]],[-186,-172.8,-228.8,-199.6,[-186,-228.7,-173,-228.8,-172.8,-199.7,-185.8,-199.6]],[132.6,140.6,260.4,288.8,[140.6,288.7,132.7,288.8,132.6,260.4,140.6,260.4]],[140.6,170.9,228.1,288.7,[170.8,288.7,140.6,288.7,140.6,271.3,143.4,271.3,143.4,259.3,148.1,259.3,148.1,257,155.8,257,155.7,228.1,170.9,228.1]],[85,127.3,259.1,288.8,[94,288.8,85,259.1,117.5,259.1,117.5,270,127.3,270,127.3,288.8]],[170.8,189.1,228.1,289.2,[188.8,289.2,170.8,288.7,170.9,228.1,189.1,228.4,189.1,240.6,189,242.6,189,256]],[75.5,132.7,227.8,288.8,[132.7,288.8,127.3,288.8,127.3,270,117.5,270,117.5,259.1,85,259.1,75.5,227.8,132.5,228.9]],[-317.6,-287.1,-173,-165.3,[-298,-173,-298,-171.5,-295.4,-171.5,-295.4,-173,-287.1,-173,-287.1,-165.4,-295.4,-165.4,-295.4,-166.8,-298,-166.8,-298,-165.4,-317.6,-165.3,-317.6,-171.4,-313.2,-171.4,-313.2,-172.1,-305.3,-172.1,-304,-173]],[-317.6,-287.2,-229.4,-214.4,[-287.2,-214.4,-317.6,-214.5,-317.6,-229.4,-287.2,-229.3]],[-317.6,-287.2,-235.3,-229.3,[-287.2,-229.3,-317.6,-229.4,-317.6,-235.3,-287.2,-235.2]],[-317.6,-287.2,-214.5,-198.9,[-287.2,-198.9,-317.6,-199,-317.6,-214.5,-287.2,-214.4]],[-308.7,-286.9,-77.9,-70.2,[-286.9,-77.9,-286.9,-70.3,-308.7,-70.2,-308.7,-77.9]],[-306.8,-286.6,-86.8,-77.9,[-286.6,-77.9,-306.8,-77.9,-306.8,-86.8,-286.6,-86.8]],[-309.7,-286.6,-93.7,-86.8,[-286.6,-86.8,-306.8,-86.8,-306.8,-89,-309.7,-89,-309.7,-93.7,-286.6,-93.7]],[-309.8,-286.5,-100.6,-93.7,[-309.7,-93.7,-309.8,-100.5,-286.5,-100.6,-286.5,-93.7]],[-158.7,-128.9,137.2,168.6,[-128.9,168.6,-158.7,168.5,-158.7,137.2,-128.9,137.3]],[-111.3,-79.3,168.6,198.7,[-79.3,168.7,-79.4,198.7,-111.3,198.6,-111.3,168.6]],[-73,-51.9,168.2,198.8,[-51.9,168.2,-51.9,198.8,-73,198.7,-72.9,168.3]],[-128.9,-62.2,137.3,198.7,[-62.2,168.3,-72.9,168.3,-73,198.7,-79.4,198.7,-79.3,168.7,-128.9,168.6,-128.9,137.3,-62.2,137.4,-62.3,139.8]],[-202.8,-158.7,137.1,168.5,[-158.7,168.5,-202.8,168.4,-202.8,137.1,-158.7,137.2]],[-212.8,-134.4,168.4,198.6,[-212.7,168.4,-134.4,168.6,-134.5,198.6,-212.8,198.4]],[-134.4,-111.3,168.6,197.2,[-111.3,168.6,-111.3,197.2,-128.1,197.2,-128.1,177.5,-134.4,177.5,-134.4,168.6]],[-50.4,-42.3,307.7,333.9,[-42.3,333.8,-50.1,333.9,-50.4,307.7,-42.5,307.7]],[-79.9,-73.8,227.5,253.9,[-73.8,253.9,-79.7,253.9,-79.9,227.5,-73.9,227.6]],[-109.5,-83.7,307.8,338.1,[-83.7,338,-109.3,338.1,-109.5,308,-83.8,307.8]],[-83.8,-50.3,307.7,338,[-50.3,334.4,-72.8,334.5,-72.8,337.9,-83.7,338,-83.8,307.8,-50.4,307.7]],[-95.8,-49.9,227.5,289.2,[-50,259.5,-49.9,289.1,-69.8,289.2,-69.8,288.3,-95.7,288.5,-95.8,255.8,-79.7,255.7,-79.7,253.9,-73.8,253.9,-73.9,227.6,-58.9,227.5,-58.8,259.6]],[-134,-87.9,308,367.8,[-109.3,338.1,-88,338,-87.9,367.8,-133.7,367.4,-133.9,342.2,-130.7,342.2,-130.7,335.6,-133.9,335.6,-134,308.1,-109.5,308]],[-42.5,-12.2,307.6,329.5,[-42.4,329.5,-42.5,307.7,-12.3,307.6,-12.2,329.3]],[-172.8,-142,-230.2,-199.3,[-142.1,-230.2,-142.3,-228.9,-142.2,-204.9,-142,-199.3,-172.7,-199.3,-172.8,-230.2]],[-209.6,-179.8,-21.5,13.3,[-179.8,9,-182.9,9,-182.9,13.2,-207.6,13.3,-209.6,-4.8,-206.9,-17.8,-206.9,-21.5,-179.9,-21.5]],[-150.8,-116.3,-21.5,6.1,[-150.7,6.1,-150.8,-17.6,-146.6,-17.6,-146.7,-21.5,-118.6,-21.5,-117.4,-20.9,-116.4,-19.9,-116.5,-14.2,-116.3,6.1]],[-182.9,-150.7,9,39.5,[-150.7,9,-150.7,37.7,-151.3,38.6,-152.6,39.5,-157,39.5,-182.9,39.4,-182.9,9]],[-226.1,-195.8,-180.3,-149.6,[-195.8,-149.6,-226.1,-149.7,-226,-180.3,-195.8,-180.3]],[-179.9,-150.7,-21.5,9,[-150.7,9,-179.8,9,-179.9,-21.5,-153,-21.5,-151.7,-20.9,-150.8,-19.5]],[-188.1,-180.6,-180.3,-158.6,[-180.6,-158.6,-188.1,-158.6,-188.1,-180.3,-180.6,-180.2]],[-172.7,-149,59.4,88.5,[-149,88.5,-172.6,88.5,-172.7,59.4,-149.1,59.4]],[-68.9,-42.1,-140.9,-133.5,[-42.1,-133.5,-68.9,-133.6,-68.9,-140.9,-43.9,-140.8]],[-68.9,-43.9,-160.5,-140.8,[-43.9,-140.8,-68.9,-140.9,-68.9,-160.5,-48.8,-160.5]],[-68.9,-48.8,-167.1,-160.5,[-48.8,-160.5,-68.9,-160.5,-68.9,-167.1,-50.5,-167.1]],[-107,-96.4,-180.1,-150,[-96.4,-150,-107,-150.1,-106.9,-180.1,-96.4,-180.1]],[-165.1,-142.1,-150.2,-119.4,[-142.1,-119.4,-165.1,-119.5,-165.1,-150.2,-142.1,-150.2]],[-178.2,-172.6,-258.7,-230.2,[-178.1,-230.2,-178.2,-258.7,-172.6,-258.7,-172.6,-230.2]],[-183,-178.1,-259.8,-230.2,[-178.1,-230.2,-182.9,-230.2,-183,-259.8,-178.2,-259.8]],[-220.1,-172.8,-149.6,-119.5,[-172.8,-149.5,-172.8,-119.5,-219.9,-120.2,-219.9,-124.7,-220.1,-149.6]],[-220.7,-213.6,-259.8,-234.5,[-213.6,-234.5,-220.6,-236.2,-220.6,-236.7,-220.7,-259.8,-213.7,-259.8]],[-227.4,-220.6,-259.8,-236.2,[-220.6,-236.7,-220.6,-236.2,-222,-236.6,-227.4,-237.8,-227.4,-241.3,-227.1,-256.3,-227.1,-259.8,-220.7,-259.8]],[-195.4,-171.6,88.5,119.2,[-171.7,88.5,-171.6,119.1,-195.3,119.2,-195.4,88.6]],[-201.1,-196.1,-101.9,-70.9,[-196.1,-70.9,-201.1,-70.9,-201,-101.9,-196.1,-101.9]],[-195.8,-188.1,-180.3,-149.6,[-188.1,-149.6,-195.8,-149.6,-195.8,-180.3,-188.1,-180.3]],[-203.5,-188,-230.1,-199.2,[-203.5,-229,-194.9,-229,-194.9,-230.1,-193.8,-229.9,-193.8,-229.2,-191.8,-227.7,-188.1,-227.7,-188,-199.3,-203.5,-199.2]],[-256.1,-220.7,88.6,96.4,[-220.7,96.3,-256.1,96.4,-256.1,88.7,-220.7,88.6]],[-256.2,-226.9,57.7,73,[-229.9,65.6,-229.9,73,-256.2,73,-256.2,57.7,-227,57.7,-226.9,65.6]],[-257.2,-236.8,-57.2,-51.1,[-236.8,-51.1,-257.2,-51.1,-257.2,-57.2,-236.8,-57.2]],[-257.2,-236.8,-62.9,-57.2,[-236.8,-57.2,-257.2,-57.2,-257.1,-62.9,-236.8,-62.9]],[-257.1,-236.8,-68.9,-62.9,[-257.1,-62.9,-257.1,-68.9,-236.8,-68.9,-236.8,-62.9]],[-226.1,-206.9,-21.5,13.4,[-206.9,-17.8,-209.6,-4.8,-207.6,13.3,-225.7,13.4,-226.1,-9.5,-226.1,-19.4,-226.1,-20.5,-226.1,-21.5,-206.9,-21.5]],[-169.4,-142.1,-259.9,-230.2,[-142.1,-230.2,-169.4,-230.2,-169.4,-259.8,-160,-259.9,-142.2,-259.9]],[-111.3,-68.9,-150.1,-119.2,[-68.9,-150,-69,-119.3,-82.2,-119.2,-108.5,-119.4,-108.5,-125.3,-111.3,-125.3,-111.3,-150.1]],[-225.7,-182.9,13.2,39.5,[-182.9,13.2,-182.9,39.4,-225.7,39.5,-225.7,38.5,-225.7,37.4,-225.7,13.4]],[-180.2,-149.8,-67.4,-39.7,[-149.8,-39.8,-180.1,-39.7,-180.2,-67.4,-149.9,-67.4]],[-161.6,-126,-102.2,-70.9,[-126,-70.9,-161.5,-70.9,-161.6,-102,-133.2,-102.2,-126.2,-101.9,-126.1,-100.1]],[-226.9,-203.5,-236.6,-199.2,[-203.5,-231.9,-203.5,-200.9,-206.3,-200.9,-206.3,-199.2,-226.5,-199.2,-226.8,-205.9,-226.9,-233.9,-222,-232.9,-222,-236.6]],[-149.1,-128.9,57.9,88.5,[-128.9,88.5,-149,88.5,-149.1,57.9,-129,57.9]],[-180.6,-172.7,-180.2,-158.5,[-172.8,-158.5,-180.6,-158.6,-180.6,-180.2,-172.7,-180.2]],[-150.7,-116.3,6.1,39.5,[-116.3,37.3,-116.9,38.6,-118.8,39.5,-146.6,39.5,-146.6,36.8,-150.7,36.8,-150.7,6.1,-116.3,6.1,-116.4,32.7]],[-210.2,-172.6,57.9,88.6,[-172.6,88.5,-210.1,88.6,-210.2,58,-205.6,57.9,-172.7,57.9]],[-171.7,-70.6,57.8,119.1,[-75.4,69.7,-70.6,69.7,-71.2,74.7,-71,80.4,-72.2,86.1,-72.1,108.6,-75.3,108.6,-75.3,118.9,-171.6,119.1,-171.7,88.5,-128.9,88.5,-129,59.7,-113.5,59.7,-113.5,57.8,-94.8,57.8,-94.8,59.6,-75.4,59.6]],[-256.2,-210.1,57.7,88.7,[-226.9,65.6,-227,57.7,-210.2,57.7,-210.1,88.6,-256.1,88.7,-256.2,73,-229.9,73,-229.9,65.6]],[-196.1,-161.5,-102,-39.6,[-161.5,-70.9,-180.1,-70.9,-180.1,-39.7,-186.2,-39.6,-186.2,-70.8,-196.1,-70.9,-196.1,-101.9,-161.6,-102]],[-213.7,-182.9,-259.8,-230.2,[-183,-249.4,-191.7,-249.4,-191.7,-243.5,-183,-243.5,-182.9,-230.2,-193.2,-230.2,-203.5,-231.9,-213.6,-234.5,-213.7,-259.8,-183,-259.8]],[-256.5,-227.1,-259.8,-241.3,[-227.4,-241.3,-246.1,-241.3,-256.5,-241.4,-256.5,-259.7,-236.1,-259.8,-236.1,-255.7,-237.7,-255.7,-237.7,-251.1,-234.7,-251.1,-234.7,-252.9,-233.1,-253,-233.1,-256.3,-227.1,-256.3]],[-256.7,-226,-180.4,-156.3,[-226.1,-156.3,-256.7,-156.3,-256.7,-180.4,-226,-180.3]],[-126.6,-111.3,-150.2,-119.4,[-111.3,-150.1,-111.3,-119.4,-126.5,-119.4,-126.6,-150.2]],[-69,-38.4,-133.6,-118.8,[-38.4,-118.8,-69,-119.7,-68.9,-133.6,-42.1,-133.5]],[-256.1,-195.3,88.6,119.3,[-195.4,88.6,-195.3,119.2,-256.1,119.3,-256.1,96.4,-220.7,96.3,-220.7,88.6]],[-159.2,-135,-308.6,-278.3,[-135,-278.3,-143.4,-278.4,-159.2,-278.3,-159.2,-308.6,-135,-308.6]],[185.2,193.2,-65,-40.3,[193.2,-40.4,185.5,-40.3,185.4,-48.9,187,-48.9,187,-51.4,185.4,-51.3,185.3,-54,186.9,-54,186.9,-56.4,185.3,-56.3,185.2,-64.9,192.9,-65]],[83.3,101.9,91.4,119.2,[101.7,91.4,101.8,101.1,97,101.1,97,109.3,101.8,109.3,101.9,119.1,83.5,119.2,83.5,109.2,88.1,109.2,88,101.8,86.8,101.1,83.4,101.1,83.3,91.5]],[105.4,143.6,-181.2,-120,[139.7,-146.8,143.6,-146.8,143.6,-120,126.3,-120.1,105.4,-120,105.4,-150.6,111.1,-150.6,111,-181.1,128.7,-181.2,130.4,-179.2,132.2,-179.2,132.2,-180.6,139.7,-180.6]],[143.6,154.9,-146.8,-120,[154.9,-120,143.6,-120,143.6,-125.9,144.8,-127.3,144.8,-139.4,143.6,-140.3,143.6,-146.8,154.9,-146.8,154.9,-139.3,154.1,-138,154.1,-128.8,154.9,-127.6]],[173.5,185.5,-64.9,-40.1,[185.5,-40.3,173.9,-40.1,173.5,-64.7,185.2,-64.9]],[110.4,133.8,-260.1,-229.5,[127.2,-229.7,110.4,-229.7,110.4,-240.3,112.3,-240.3,112.3,-260.1,133.7,-260,133.8,-259.3,133.8,-229.5]],[104.8,111.1,-181.1,-150.6,[111.1,-150.6,104.8,-150.6,104.8,-181.1,111,-181.1]],[150.1,168,-64.6,-40.5,[168,-40.7,150.3,-40.5,150.3,-43.7,150.1,-64.2,167.7,-64.6]],[206.5,226.1,-67.4,-40.6,[225.8,-57.3,221.7,-57.2,221.9,-46.5,226,-46.5,226.1,-40.8,206.9,-40.6,206.8,-49.8,211.8,-49.9,212.9,-50.9,212.8,-56.6,211,-58.6,206.6,-58.5,206.5,-67.1,225.7,-67.4,225.9,-59]],[192.8,206.9,-67.1,-40.4,[206.9,-40.6,193.2,-40.4,192.8,-66.9,206.5,-67.1]],[192.4,202.5,-150.2,-120,[202.5,-120,192.4,-120,192.4,-150.2,202.4,-150.2]],[187.1,208.6,57.1,93.4,[208.6,93.3,203.1,93.4,203.1,91.4,199.3,91.4,199.3,93.3,187.3,93.3,187.1,57.2,208.3,57.1,208.4,62.5]],[165,187.2,57.2,87.5,[187.2,87.4,165.1,87.5,165,57.3,187.1,57.2]],[163.8,187.3,87.4,118.8,[187.3,90.6,170.6,90.6,170.8,118.7,164,118.8,163.8,91.3,165.2,91.3,165.1,87.5,187.2,87.4]],[151.2,162.4,-181.2,-154.3,[162.4,-171.7,158.7,-171.7,158.7,-163.7,162.4,-163.7,162.4,-154.3,151.2,-154.3,151.2,-181.2,162.4,-181.2]],[139.7,151.2,-181.2,-153.4,[151.2,-174.8,149.8,-174.8,149.8,-160.1,151.2,-160.1,151.2,-153.4,139.7,-153.4,139.7,-160.2,140.8,-161.6,140.8,-174.8,139.7,-174.8,139.7,-181.2,151.2,-181.2]],[136.9,155.2,9.1,39.2,[155.2,9.1,155.2,39.2,148.6,39.2,148.6,33.6,143.2,33.6,143.2,39.2,136.9,39.2,136.9,9.1]],[130.9,141.4,57.4,91.4,[141.4,65.3,139.1,65.3,139.2,72.7,141.4,72.7,141.4,80.3,140,80.3,140.1,91.4,132.6,91.4,132.5,80.2,130.9,80.2,130.9,73.3,132.8,73.3,132.8,65.4,131,65.4,131,57.5,141.4,57.4]],[121,126.3,-100.9,-70.7,[126.3,-70.8,121.4,-70.7,121,-100.8,125.8,-100.9]],[116.6,121.4,-99.8,-74,[121.4,-74.1,117,-74,116.6,-99.7,121,-99.8]],[111.8,117,-100.8,-74,[117,-74,112.2,-74,111.8,-100.7,116.6,-100.8]],[116.9,126.4,57.5,91.5,[126.3,69.1,124.9,69.1,125,74.7,126.3,74.7,126.4,91.5,120,91.5,119.9,88.8,117.1,88.8,117,74.6,121.5,74.6,121.5,68.7,116.9,68.7,116.9,57.5,126.2,57.5]],[107.5,112.2,-100.7,-73.9,[112.2,-74,107.9,-73.9,107.5,-100.6,111.8,-100.7]],[76.1,95.8,-339.6,-304.8,[76.1,-307.8,76.1,-339.6,95.8,-339.5,95.8,-304.8]],[102.7,107.8,-100.6,-76.8,[107.8,-76.8,103.1,-76.8,102.7,-100.6,107.5,-100.6]],[100.5,121.9,-67.8,-40.1,[100.5,-67.5,121.7,-67.8,121.9,-40.2,100.9,-40.1]],[98.3,103.1,-100.6,-73.8,[103.1,-73.8,98.7,-73.8,98.3,-100.5,102.7,-100.6]],[99.8,105.4,-150.6,-120,[105.4,-150.6,105.4,-120,99.9,-120,99.8,-150.6]],[93.3,99.9,-150.6,-120,[99.9,-120,93.4,-120,93.3,-150.6,99.8,-150.6]],[98.5,114.5,-21.6,9.1,[114.5,9,98.5,9.1,98.5,-21.6,114.5,-21.6]],[89.2,98.6,-100.5,-72,[98.6,-78.7,96.3,-78.7,96.4,-72.1,89.6,-72,89.2,-100.4,98.3,-100.5]],[83.5,104.8,-179.4,-150.6,[104.8,-154,101.5,-154,101.5,-150.6,89.2,-150.6,89.2,-154,83.5,-154,83.5,-179.4,104.8,-179.4]],[78.6,93.4,-150.6,-119.9,[93.3,-150.6,93.4,-120,78.7,-119.9,78.6,-150.6]],[55.8,96.9,-310.8,-278.8,[55.8,-278.8,55.8,-310.8,96.9,-304.6,96.9,-298.1,96.8,-292.5,96.9,-278.8]],[89.1,101.7,57.6,91.5,[101.7,91.4,89.3,91.5,89.1,57.6,101.5,57.6]],[72.2,78.7,-150.6,-119.9,[78.7,-119.9,72.2,-119.9,72.2,-150.6,78.6,-150.6]],[82.2,89.3,57.6,91.5,[89.3,91.5,84.4,91.5,84.2,69.6,82.2,69.6,82.2,57.7,89.1,57.6]],[74.8,82.4,57.7,94.7,[82.4,94.7,75,94.7,74.8,57.7,82.2,57.7]],[47.9,55.8,-312,-278.3,[55.8,-310.8,55.8,-278.3,47.9,-278.3,47.9,-312]],[43,47.9,-293.8,-278.3,[47.9,-278.3,43,-278.4,43,-293.8,47.9,-293.8]],[17.3,42.2,-131.9,-119.7,[17.3,-119.7,17.3,-131.8,42.1,-131.9,42.2,-119.9]],[37.5,43,-293.8,-278.4,[43,-278.4,37.5,-278.4,37.5,-293.8,43,-293.8]],[17.2,48.9,-102.2,-94.2,[48.9,-94.7,17.3,-94.2,17.2,-101.7,48.8,-102.2]],[17.9,41.7,-252.6,-244.5,[41.7,-244.5,17.9,-244.5,17.9,-252.6,41.6,-252.6]],[17.2,47.9,-301.7,-293.8,[47.9,-293.8,17.2,-293.8,17.2,-301.7,47.9,-301.6]],[17.2,47.9,-308.8,-301.6,[47.9,-301.6,17.2,-301.7,17.2,-308.8,47.9,-308.8]],[114.5,140.3,-21.6,39.2,[140.3,9.1,136.9,9.1,136.9,39.2,123.2,39.2,123.2,9,114.5,9,114.5,-21.6,139.5,-21.6,139.5,3.2,140.3,3.2]],[126.2,132.8,57.5,91.5,[131,65.4,132.8,65.4,132.8,73.3,130.9,73.3,130.9,80.2,132.5,80.2,132.6,91.4,126.4,91.5,126.2,57.5,131,57.5]],[74.1,100.9,-101.2,-40.5,[89.7,-70.5,100.5,-70.6,100.9,-40.8,74.6,-40.5,74.3,-48.7,74.3,-49.7,76.9,-49.8,76.8,-54.8,74.3,-54.7,74.1,-70.2,85.1,-70.4,84.7,-101.1,89.2,-101.2]],[140.3,150,-21.6,5.9,[149.9,5.9,140.3,5.9,140.3,-.8,141.4,-1.6,141.4,-13.9,140.3,-14.8,140.3,-21.6,150,-21.6]],[150,198.9,-102,-64.2,[150.1,-64.2,150.1,-69.9,150,-70.5,160.8,-70.6,160.7,-72.1,157.6,-72.1,157.5,-81.4,160.6,-81.5,160.5,-89,156.6,-88.9,156.4,-101.4,198.5,-102,198.9,-72.1,188.3,-72,188.1,-85.1,178.6,-85,178.8,-72.7,185.1,-72.8,185.2,-64.9]],[125.8,131,-101,-70.8,[131,-70.8,126.3,-70.8,125.8,-100.9,128.3,-101,130.5,-101]],[167.7,173.9,-64.7,-40,[173.9,-40.1,168,-40,167.7,-64.6,173.5,-64.7]],[139.1,165.2,57.2,91.4,[165.2,91.3,140.1,91.4,140,80.3,141.4,80.3,141.4,72.7,139.2,72.7,139.1,65.3,141.4,65.3,141.4,57.4,157.7,57.2,165,57.3]],[130.5,154.9,-101.3,-70.2,[131,-70.2,130.5,-101,154.4,-101.3,154.9,-70.5]],[154.9,202.4,-181.2,-120,[192.4,-150.2,192.4,-120,154.9,-120,154.9,-136,157.4,-136,157.3,-154.3,162.4,-154.3,162.4,-181.2,202.4,-181.2,202.4,-150.2]],[90.6,127.3,-229.7,-199.3,[127.2,-229.7,127.3,-199.3,90.7,-199.3,90.6,-229.7]],[17.9,54,-259.6,-229.7,[54,-229.7,17.9,-229.7,17.9,-244.5,41.7,-244.5,41.6,-259.6,47.9,-259.6,47.9,-258.6,54,-258.6]],[101.5,120.1,57.5,119.1,[117.1,88.8,119.9,88.8,120.1,119,101.9,119.1,101.5,57.6,116.9,57.5]],[170.6,208.7,90.6,118.7,[187.3,93.3,199.3,93.3,199.3,91.4,203.1,91.4,203.1,93.4,208.6,93.3,208.7,118.5,176.6,118.6,170.8,118.7,170.6,90.6,187.3,90.6]],[17.9,66.7,-229.7,-199.3,[66.6,-229.7,66.7,-199.3,18,-199.4,17.9,-229.7]],[155.2,185.5,9.1,39.2,[163.2,10.9,165.3,10.9,166.9,12.1,166.9,15.2,165.3,15.2,165.3,19.2,167.3,19.2,167.3,17.7,173.5,17.7,173.5,19.2,175,19.2,175,11.1,176.6,11.1,176.6,9.1,183.7,9.1,183.7,11.1,185.5,11.1,185.5,17.6,184.6,18.1,184.6,29.8,185.5,30.7,185.5,39.2,155.2,39.2,155.2,30.6,156.3,29.8,156.3,18.9,155.2,18.3,155.2,10.7,156.8,10.7,156.8,9.1,163.2,9.1]],[17.2,37.5,-293.8,-278.4,[37.5,-278.4,17.2,-278.4,17.2,-293.8,37.5,-293.8]],[17.9,41.6,-260.1,-252.6,[41.6,-252.6,17.9,-252.6,17.9,-260.1,41.6,-260.1,41.6,-259.6]],[185.5,219.4,8.8,39.3,[219.3,8.8,219.4,39.3,185.5,39.2,185.5,11.1,185.5,9.1]],[20.8,98.5,-22.8,39.2,[98.5,9.1,87.8,9.1,87.9,34.2,87.8,37,87.8,39.2,36.6,39,29.8,29.4,20.8,-22.8,98.5,-21.6]],[17.1,72.2,-150.6,-119.9,[72.2,-150.6,72.2,-119.9,42.2,-119.9,42.1,-131.9,17.3,-131.8,17.1,-150.6,22.4,-150.5]],[132.5,155.8,228.1,260.4,[132.5,228.9,155.7,228.1,155.8,257,148.1,257,148.1,259.3,143.4,259.3,143.4,260.3,140.6,260.4,132.6,260.4]],[-66.3,-58.9,222.2,227.6,[-66.3,227.6,-65.5,222.2,-59.8,222.2,-58.9,227.5]],[-98.5,-85.6,222.2,227.7,[-98.5,227.7,-98.5,222.3,-85.7,222.2,-85.6,227.6]],[-140.6,-130.1,225.4,227.9,[-140.6,227.9,-140.6,227.2,-138.2,225.5,-132.7,225.4,-130.1,226.7,-130.1,227.8]],[-171,-168,223.2,228.1,[-170.5,228.1,-171,228.1,-171,223.2,-168,223.2,-168,228.1]],[-155.9,-140.6,222.4,228,[-155.9,228,-155.9,222.7,-140.6,222.4,-140.6,227.2,-140.6,227.9]],[54,101.8,-260.2,-229.7,[54,-260.1,101.8,-260.2,101.7,-229.7,54,-229.7]],[-40.5,-37.3,-135.4,-131.3,[-38.2,-135.4,-37.3,-131.9,-39.6,-131.3,-40.5,-134.8]],[-134.5,-128.1,177.5,198.6,[-134.5,198.6,-134.4,177.5,-128.1,177.5,-128.1,198.6]],[35.5,38.4,100.3,104.8,[37.5,100.3,38.4,104.4,36.4,104.8,35.5,100.7]],[-12.6,-7.7,99.9,112.2,[-12.6,99.9,-7.7,99.9,-7.7,112.2,-12.5,112.2]],[-6.1,-3.9,65.6,69.6,[-3.9,65.6,-3.9,69.6,-6.1,69.6,-6.1,65.7]],[81.6,85.3,269.6,274.1,[84.2,269.6,85.3,273.4,82.7,274.1,81.6,270.4]],[-257.2,-201,-101.9,-40.3,[-257.1,-68.9,-257.1,-101.8,-201,-101.9,-201.1,-40.4,-257.2,-40.3,-257.2,-51.1,-236.8,-51.1,-236.8,-68.9]],[109.4,113.4,-125.2,-121.9,[109.7,-125.2,113.4,-125,113.1,-121.9,109.4,-122.2]],[135.7,139.7,-125.9,-122.7,[135.9,-125.9,139.7,-125.8,139.4,-122.7,135.7,-123]],[17.1,36.2,178.8,199.2,[17.1,199,18.1,179.7,30.8,178.8,36.2,199.2]],[18.1,30.8,156.4,179.7,[18.1,179.7,18.3,156.4,25,156.4,30.8,178.8]],[221.9,252.6,-10.7,31.1,[222.3,25.9,221.9,-5.7,225.6,-10.7,248.1,-10.7,252.3,-7.4,252.6,22,252.6,27.1,248.3,30.8,225.5,31.1]],[19.2,60.8,230.8,289.1,[44.8,230.8,60.8,289,19.2,289.1,20.4,285.6,44.2,232.5]],[133.8,162.9,-246,-210.5,[162.9,-210.8,152.5,-210.6,133.8,-210.5,133.8,-245.6,162.8,-246]],[162.8,240.9,-249.2,-209.1,[240.9,-209.5,162.9,-209.1,162.8,-248.8,240.8,-249.2]],[208.5,254.1,68,107.8,[254,107.6,236.4,107.5,208.7,107.8,208.5,68,254.1,68.4]],[208.4,254.1,62.3,113,[244.4,62.3,244.3,68.3,254.1,68.4,254,107.6,236.4,107.5,236.5,112.7,208.7,113,208.4,62.5]],[127.3,152.5,-223.6,-200.5,[133.8,-223.5,133.8,-210.5,152.5,-210.6,152.4,-200.6,127.3,-200.5,127.3,-223.6]],[133.8,198.9,-259.5,-245.6,[198.9,-259.5,198.9,-249,162.8,-248.8,162.8,-246,133.8,-245.6,133.8,-259.3]],[-256.5,-226.5,-241.4,-199,[-246.1,-241.3,-227.4,-241.3,-227.4,-237.2,-226.9,-237.2,-226.8,-205.9,-226.5,-199.2,-256.5,-199,-256.5,-241.4]],[-95.8,-69.7,-179.8,-150.5,[-69.7,-179.5,-69.7,-170.4,-69.9,-150.5,-95.8,-150.7,-95.6,-170.6,-95.6,-179.8]],[-250.7,-229.4,-153.7,-126.3,[-229.6,-153.7,-229.4,-126.5,-250.5,-126.3,-250.7,-153.5]],[-26.9,-14,-210.8,-199.2,[-14.6,-199.2,-26.1,-199.2,-26.9,-209.2,-14,-210.8]],[-226.7,-219.9,-142.2,-124.6,[-220,-142.2,-219.9,-124.7,-226.6,-124.6,-226.7,-142.2]],[-34,-10.6,-252.5,-208.9,[-34,-250.2,-15.8,-252.5,-10.6,-211.2,-28.8,-208.9]],[-41,-10.6,-259.9,-208.9,[-28.8,-208.9,-30.2,-215.4,-41,-259.9,-13.1,-259.9,-10.6,-211.2,-15.8,-252.5,-34,-250.2]],[-253.8,-229.6,-156.3,-132.9,[-253.8,-156.3,-229.7,-156.2,-229.6,-153.7,-252.3,-153.5,-252.2,-132.9,-253.4,-132.9]],[-252.3,-229.3,-153.5,-124.3,[-250.7,-153.5,-250.5,-126.3,-229.4,-126.5,-229.3,-124.6,-252.1,-124.3,-252.3,-153.5]],[-172.8,-106.9,-180.2,-150.1,[-172.7,-180.2,-106.9,-180.1,-107,-150.1,-126.6,-150.2,-165.1,-150.2,-172.8,-150.1]],[-65.9,-18,-21.9,41.1,[-60.6,41.1,-65.5,41.1,-65.9,35.8,-53.9,35.8,-53.9,39,-48.5,39,-48.5,26.8,-45.8,26.8,-52.1,23.3,-51.9,-13.2,-50,-13.2,-49.9,-18.8,-61.1,-18.8,-61,-21.1,-59.1,-21.8,-22.3,-21.9,-22.3,-20.9,-44,-15.9,-44.2,32.1,-21.9,38.8,-18.1,39,-18,40.3]],[-106.3,-48.5,-18.8,39.7,[-106.2,34.7,-103,34.8,-102.8,-6.9,-105.9,-6.9,-105.8,-18.3,-100.9,-18.3,-100.9,-15.7,-61.1,-15.6,-61.1,-18.8,-49.9,-18.8,-50,-13.2,-51.9,-13.2,-52.1,26.8,-48.5,26.8,-48.5,39,-53.9,39,-53.9,35.8,-94.1,35.7,-94.2,39.7,-106.3,39.7]],[15.2,22.8,137.5,150.5,[15.3,150.5,15.2,137.6,22.6,137.5,22.8,150.4]],[-22.3,-12.9,-21.9,35.3,[-22,33.5,-22.3,-21.9,-19,-10.9,-13.2,-12.2,-12.9,35.3]],[-94.5,-60.7,-6.9,26.7,[-60.7,26.7,-94.2,26.6,-94.5,-6.9,-61,-6.8]],[-44.2,-26.5,-19.9,35.5,[-44.2,32.1,-44,-15.9,-26.7,-19.9,-26.5,18.4,-33,18.8,-33.1,35.5]],[-33.1,-21.9,-20.9,38.8,[-21.9,38.8,-33.1,35.5,-33,18.8,-26.5,18.4,-26.7,-19.9,-22.3,-20.9]],[-63.1,-45.8,17.4,26.8,[-63.1,26.7,-63,17.4,-45.8,26.8]],[-109.1,-92.1,-7,2.3,[-92.2,2.3,-109.1,-7,-105.9,-6.9,-92.1,-6.9]],[-94.2,-85,24.5,41.5,[-85,24.5,-94.1,41.5,-94.2,39.7,-94.1,35.7,-94.2,24.5]],[197.2,257.5,-17.6,22,[225.6,-10.7,197.2,-9.8,197.2,-12.7,197.2,-13.3,197.2,-16.2,202.4,-16.5,253.4,-17.6,255.2,-16.9,256.4,-15.6,257.2,-13.7,257.5,-11.1,257.5,19.1,256.6,20.7,254.5,21.9,252.6,22,252.3,-7.4,248.1,-10.7]],[66.3,102.6,143.7,181.6,[66.3,181.5,66.7,143.7,102.6,144,102.5,146.9,69.7,146.6,69.2,181.6]],[69,125.2,146.6,197.5,[69,188.6,69.2,181.6,69.7,146.6,102.5,146.9,125.2,146.8,125.2,197.5,75.8,197.4,74.1,197.1,72.6,196.4,71.3,195.1,70.3,193.9,69.6,192.3,69,190.6]],[71.8,120.5,150.1,193.6,[120.5,156.4,120.5,187.3,120.3,189,119.5,190.4,118.5,191.5,117.7,192.2,116.3,193,114.8,193.5,77.1,193.6,75.5,193.1,74.1,192.2,73.3,191.1,72.7,190.1,72,188.6,71.8,187.1,71.8,156.1,72.1,154.5,73,153.1,74,152.1,74.9,151.4,76.2,150.6,77.9,150.1,115.1,150.1,116.7,150.5,118,151.4,118.9,152.5,119.6,153.5,120.2,154.9]],[85.5,107.4,160.8,181.7,[85.6,160.8,107.4,160.9,107.3,181.7,85.5,181.7]],[88,105.1,162.8,179.9,[96.8,162.8,105.1,171.3,96.3,179.9,88,171.4]],[63.7,94.6,140.9,174.6,[63.7,174.6,64.2,140.9,94.6,141.2,94.6,143.9,66.7,143.7,66.4,174.6]],[92.4,128.3,162.5,200.3,[128.2,162.5,128.3,199.5,103.7,200.3,92.4,200.3,92.4,197.5,125.2,197.5,125.3,162.5]],[57.5,128.2,136,162.5,[57.5,136,128.2,138,128.2,162.5,125.3,162.5,125.2,146.8,102.5,146.9,102.6,144,94.6,143.9,94.6,141.2,64.2,140.9,63.8,140.3,62.9,138.9,61.9,138,60.5,137,59,136.3]],[49.3,63.7,137.2,151.6,[57.3,137.2,58.6,137.5,59.9,138,61.2,138.9,62,139.7,62.8,140.8,63.4,142.3,63.7,144.3,63.6,145.7,63,147.5,62.4,148.5,61.2,149.9,58.8,151.2,56.1,151.6,54.4,151.3,53.4,150.9,53,150.7,52.1,150.1,51.3,149.3,50.4,148.3,49.6,146.6,49.3,145.2,49.3,143.9,49.7,142,50.5,140.4,51.7,139,52.7,138.2,54.1,137.6,55.8,137.2]],[48.5,103.7,147,201,[49.4,148.9,50.4,150.1,51.4,151,52.3,151.6,53,152,54.1,152.4,56.1,152.8,59.2,152.3,61.9,150.8,63.4,149.2,64,148.1,63.7,174.6,66.4,174.6,66.3,181.5,69.2,181.6,69,188.6,69,190.6,69.6,192.3,70.3,193.9,71.3,195.1,72.6,196.4,74.1,197.1,75.8,197.4,92.4,197.5,92.4,200.3,103.7,200.3,103.7,201,85.2,201,76.1,200.3,70.5,199.7,67,198.7,64.9,197.4,63.1,195.4,62,193.3,59.5,187.4,48.5,147]],[31.7,45.9,-73.3,-57.1,[31.7,-73.1,45.8,-73.3,45.9,-57.2,31.9,-57.1]],[36.6,74.3,-82,-48.3,[74,-82,74.3,-48.7,36.9,-48.3,36.9,-57.1,45.9,-57.2,45.8,-73.3,36.6,-73.2,36.6,-81.7]],[17.3,84.8,-101.1,-39.6,[48.9,-94.7,48.8,-100.7,84.7,-101.1,84.8,-94.3,41.4,-94.4,41.3,-81.7,36.6,-81.7,36.6,-73.2,31.7,-73.1,31.8,-69.4,27.1,-65.5,31.8,-61.2,31.9,-57.1,36.9,-57.1,36.9,-48.3,74.3,-48.7,74.6,-40.5,18.1,-39.6,17.3,-94.2]],[27.1,31.8,-69.4,-61.2,[31.8,-61.2,27.1,-65.5,31.8,-69.4]],[41.3,85.1,-94.4,-70.2,[41.3,-81.7,41.4,-94.4,84.8,-94.3,85.1,-70.4,74.1,-70.2,74,-82]],[-95.8,-69.7,-170.6,-150.5,[-95.6,-170.6,-69.7,-170.4,-69.9,-150.5,-95.8,-150.7]],[213,225.4,228.5,237.5,[225.2,237.5,213,237.4,213.1,228.5,225.4,228.5]],[-142.3,-92.2,-259.9,-204.9,[-107.3,-210,-107.3,-204.9,-127.2,-204.9,-127.2,-210.1,-137.2,-210.1,-137.2,-221.2,-142.3,-221.2,-142.3,-228.9,-142.1,-230.2,-142.2,-243.5,-137.1,-243.5,-137.1,-254.7,-127.1,-254.7,-127,-259.9,-107.2,-259.8,-107.2,-254.7,-97.3,-254.7,-97.3,-243.5,-92.2,-243.5,-92.2,-221.2,-97.4,-221.2,-97.4,-210]],[-142.3,-92.1,-259.9,-204.9,[-92.2,-243.5,-97.3,-243.5,-97.4,-221.2,-92.2,-221.2,-92.3,-210,-97.4,-210,-97.4,-204.9,-107.3,-204.9,-107.3,-210,-127.2,-210.1,-127.2,-204.9,-137.2,-204.9,-137.2,-210.1,-142.2,-210.1,-142.3,-221.2,-137.2,-221.2,-137.1,-243.5,-142.2,-243.5,-142.2,-254.7,-137.1,-254.7,-137.1,-259.9,-127,-259.9,-127.1,-254.7,-107.2,-254.7,-107.2,-259.8,-97.2,-259.8,-97.3,-254.7,-92.1,-254.7]],[-142.2,-137.2,-210.1,-204.9,[-137.2,-204.9,-142.2,-204.9,-142.2,-210.1,-137.2,-210.1]],[-127.2,-107.3,-221.2,-210,[-107.3,-221.2,-107.3,-210,-127.2,-210.1,-127.2,-221.2]],[-127.1,-107.2,-254.7,-243.5,[-107.2,-243.5,-127.1,-243.5,-127.1,-254.7,-107.2,-254.7]],[-124.7,-109.7,-241,-223.7,[-109.7,-241,-109.8,-223.7,-124.7,-223.7,-124.6,-241]],[-97.3,-92.1,-259.8,-254.7,[-97.3,-254.7,-97.2,-259.8,-92.1,-259.8,-92.1,-254.7]],[-127.2,-107.2,-243.5,-221.2,[-107.2,-243.5,-107.3,-221.2,-127.2,-221.2,-127.1,-243.5]],[-137.2,-127.1,-243.5,-221.2,[-137.2,-221.2,-137.1,-243.5,-127.1,-243.5,-127.2,-221.2]],[-142.2,-137.1,-259.9,-254.7,[-137.1,-254.7,-142.2,-254.7,-142.2,-259.9,-137.1,-259.9]],[-97.4,-92.3,-210,-204.9,[-92.3,-210,-92.3,-204.9,-97.4,-204.9,-97.4,-210]],[-107.3,-97.3,-243.5,-221.2,[-97.3,-243.5,-97.4,-221.2,-107.3,-221.2,-107.2,-243.5]],[-75.7,-58.7,-256.3,-204,[-65,-204.2,-64.8,-208.9,-62.9,-208.9,-73.5,-252.2,-75.5,-252.4,-75.7,-256.3,-69.2,-256.2,-69.3,-251.3,-68.2,-251.6,-58.7,-208.5,-59.8,-208.6,-60.1,-204]],[-92.3,-78.5,-253.1,-209.9,[-92.1,-253.1,-84.5,-253,-83.1,-250.1,-81.3,-245.8,-79.8,-241.4,-79,-237.2,-78.5,-231.2,-78.9,-224.7,-79.5,-220.4,-80.5,-216.8,-81.8,-213.5,-83.6,-209.9,-92.3,-210]],[-92.3,-62.9,-256.4,-204.2,[-92.3,-210,-83.6,-209.9,-81.8,-213.5,-80.5,-216.8,-79.5,-220.4,-78.9,-224.7,-78.5,-231.2,-79,-237.2,-79.8,-241.4,-81.3,-245.8,-83.1,-250.1,-84.5,-253,-92.1,-253.1,-92.1,-256.4,-75.7,-256.3,-75.5,-252.4,-73.5,-252.2,-62.9,-208.9,-64.8,-208.9,-65,-204.2,-92.3,-204.9]],[-92.1,-75.7,-259.9,-256.3,[-92.1,-256.4,-92.1,-259.8,-75.7,-259.9,-75.7,-256.3]],[-142.2,-65,-204.9,-199.3,[-65,-199.8,-142,-199.3,-142.2,-204.9,-92.3,-204.9,-65,-204.2]],[213.9,258.8,-176.9,-123.2,[214.9,-176.4,214.9,-176.9,258.3,-176.5,258.3,-176.1,258.8,-176.1,258.2,-123.6,257.8,-123.6,257.8,-123.2,214.3,-123.5,214.3,-124,213.9,-124,214.4,-176.5]],[-217,-159.2,-308.6,-282.4,[-196.3,-298.8,-196.3,-308.6,-180.2,-308.6,-180.2,-298.8,-159.2,-298.8,-159.2,-282.5,-217,-282.4,-216.9,-298.7]],[186.1,257.5,140.5,166.5,[186.1,165.3,186.6,140.5,257.5,141.7,257,166.5]],[20.4,44.2,232.5,285.6,[20.4,285.6,20.7,232.6,33.3,232.5,44.2,232.5]],[33.3,44.8,230.8,232.5,[33.3,230.8,44.8,230.8,44.2,232.5,33.3,232.5]],[18.9,33.3,230.8,289.1,[20.7,232.6,20.4,285.6,19.2,289.1,18.9,230.9,33.3,230.8,33.3,232.5]],[67,72.5,70.7,86.2,[67,70.7,72.4,70.7,72.5,86.2,67,86.2]],[47.1,72.5,70.7,110.4,[47.1,70.8,67,70.7,67,86.2,72.5,86.2,72.5,103.5,67.7,103.5,67.7,110.3,47.1,110.4]],[-207.4,-133.7,308.9,367.8,[-206.7,326.2,-206.7,318,-207.3,317.9,-207.4,315.8,-207.2,308.9,-135,309.1,-135,310.4,-134,310.4,-133.7,367.4,-207.3,367.8,-207.4,361.5,-206.8,361.6,-206.8,348.3,-185.1,348.4,-185,326.3]],[-38.5,-22.8,-83.2,-59.3,[-36,-83.2,-33.6,-83.1,-31.8,-82.8,-30.2,-82.2,-28.4,-81.2,-26.5,-79.8,-25,-78.1,-23.8,-76,-23.1,-74,-22.8,-71.5,-22.9,-69.5,-23.4,-67.5,-24.5,-65,-25.9,-63,-26.8,-62.3,-28.2,-61.2,-30,-60.2,-31.8,-59.6,-33.6,-59.3,-38.3,-59.3,-38.5,-83.2]],[-37.4,-31.3,-100.6,-86.8,[-37.4,-100.6,-34.4,-100.3,-31.3,-86.8,-37.3,-86.9]],[-30,-21.2,-54.9,-42.1,[-24.1,-54.8,-21.2,-42.1,-29.9,-42.1,-30,-54.9]],[-119.7,-111.6,-70.4,-56.4,[-111.7,-56.5,-119.5,-56.4,-119.7,-70.4,-111.6,-70.4]],[-56.9,-47.5,-86.9,-54.9,[-47.5,-54.9,-56.6,-54.9,-56.9,-86.7,-47.8,-86.9]],[-94.4,-72.2,-81.4,-59.2,[-89.6,-79.4,-89.1,-79.8,-88.4,-80.2,-87.5,-80.6,-86.9,-80.8,-85.8,-81.1,-84.7,-81.3,-83.6,-81.4,-82.8,-81.4,-81.5,-81.3,-79.9,-80.9,-78.8,-80.5,-77.7,-79.9,-76.6,-79.2,-75.3,-78,-74.4,-77,-73.7,-75.9,-73.1,-74.8,-72.7,-73.7,-72.3,-72,-72.2,-70.5,-72.2,-69.2,-72.4,-67.8,-72.9,-66.4,-73.5,-65,-74.3,-63.8,-75.1,-62.8,-76.2,-61.8,-77,-61.1,-78,-60.6,-79.3,-59.9,-80.2,-59.6,-81,-59.4,-82.1,-59.2,-83.2,-59.2,-84.4,-59.2,-85.6,-59.4,-86.6,-59.7,-87.7,-60.1,-88.4,-60.4,-89.2,-60.9,-90.3,-61.7,-91.4,-62.7,-92,-63.3,-92.8,-64.6,-93.6,-66.2,-94.1,-67.7,-94.3,-69,-94.4,-70.3,-94.3,-71.7,-94,-73.2,-93.5,-74.5,-92.9,-75.8,-91.8,-77.4,-90.8,-78.4]],[-47.8,-38.2,-86.9,-54.9,[-38.5,-86.9,-38.2,-54.9,-47.5,-54.9,-47.8,-86.9]],[-111.7,-101.1,-86.3,-54.4,[-101.3,-86.3,-101.1,-54.5,-111.7,-54.4,-111.5,-86.2]],[-101.3,-65.6,-88.7,-52.5,[-65.9,-88.7,-65.6,-54.8,-65.7,-52.9,-101.1,-52.5,-101.3,-88.4]],[-120.6,-37.3,-100.6,-86.1,[-37.4,-100.6,-37.3,-86.9,-120.5,-86.1,-120.6,-100.2]],[-137.3,-29.9,-54.9,-39.9,[-30,-54.9,-29.9,-42.1,-29.9,-40.4,-137.3,-39.9,-137.3,-54.1]],[-317.1,-287,9.3,39.5,[-287,39.5,-317,39.5,-317.1,9.3,-287.1,9.3]],[-317.3,-287.1,-21.5,9.3,[-314.1,9.3,-314.1,1.3,-317.2,1.3,-317.3,-21.4,-287.1,-21.5,-287.1,9.3]],[-317.6,-287.1,-180.4,-173,[-316.2,-173,-317.6,-174.1,-317.6,-180.3,-287.1,-180.4,-287.1,-173]],[-191.5,-104.3,227.7,288.9,[-104.3,288.4,-179.5,288.9,-179.6,257.4,-190.3,257.4,-191.5,228.2,-171,228.1,-170.5,228.1,-168,228.1,-166.8,228.1,-107.4,227.7,-104.6,227.7]],[-49.8,-13.2,-312.6,-280.3,[-13.2,-280.3,-45,-280.3,-49.8,-312.5,-13.3,-312.6]],[-105,-93.5,-295,-280.6,[-93.7,-295,-93.5,-285.3,-93.6,-284.5,-93.9,-283.6,-94.5,-282.6,-95.2,-281.8,-96.1,-281.3,-97.3,-280.7,-105,-280.6,-105,-294.9]],[-135.1,-90.6,-333.8,-283.7,[-106.6,-319.9,-91.3,-320,-90.6,-291.1,-105,-290.7,-105,-283.7,-110.1,-283.7,-110,-315,-135.1,-314.5,-134.9,-324.6,-125.1,-325,-125,-333.8,-102,-333.7,-101.8,-326.9,-106.8,-326.8]],[-102,-87.4,-333.9,-280.7,[-102,-333.7,-94.5,-333.9,-92.8,-333.4,-91.4,-332.6,-90.1,-331.3,-89,-329.9,-88.1,-328.2,-87.7,-325.7,-87.4,-290,-88.1,-286.2,-89.6,-283.9,-91.8,-281.9,-94,-281,-97.3,-280.7,-96.1,-281.3,-95.2,-281.8,-94.5,-282.6,-93.9,-283.6,-93.6,-284.5,-93.5,-285.3,-93.6,-291,-90.6,-291.1,-91.3,-320,-95.1,-320,-95.1,-322.6,-95.3,-323.3,-95.7,-324.2,-96.3,-325.2,-97,-325.9,-97.9,-326.4,-99.2,-327,-101.8,-326.9]],[-135.1,-77.7,-333.9,-278.3,[-94.5,-333.9,-87.4,-333.9,-86.2,-333.4,-85.2,-332.5,-84.4,-331.2,-83.5,-329,-77.7,-284.2,-78.1,-282.9,-78.7,-281.6,-79.1,-281,-80.1,-280,-80.6,-282,-82.4,-279.1,-116.5,-281.1,-135,-278.3,-135,-311.8,-135.1,-314.5,-110,-315,-110.1,-283.7,-105,-283.7,-105,-280.6,-97.3,-280.7,-94,-281,-91.8,-281.9,-89.6,-283.9,-88.1,-286.2,-87.4,-290,-87.7,-325.7,-88.1,-328.2,-89,-329.9,-90.1,-331.3,-91.4,-332.6,-92.8,-333.4]],[-106.8,-93.2,-317.7,-294.9,[-95.1,-317.7,-93.7,-317.6,-93.2,-294.9,-93.7,-295,-105,-294.9,-106.4,-294.9,-106.8,-309.2,-106.3,-309.1,-95,-309.1]],[181.9,238.2,181.2,192.8,[194.6,181.2,238.2,192.8,181.9,191.8]],[238.2,252.1,166.4,193,[251.6,193,238.2,192.8,251.8,166.9,252.1,166.4]],[194.6,252.1,165.5,192.8,[252.1,166.4,251.8,166.9,238.2,192.8,194.6,181.2,196.2,165.9,196.2,165.5]],[181.9,196.2,165.2,191.8,[196.2,165.5,196.2,165.9,194.6,181.2,181.9,191.8,182.4,165.2]],[199.1,257.5,140.7,151.4,[257.5,141.7,245.1,151.4,199.1,142.3,199.2,140.7]],[186.1,199.2,140.5,165.3,[186.6,140.5,199.2,140.7,186.3,164.9,186.1,165.3]],[186.3,247.9,140.7,165.8,[199.1,142.3,245.1,151.4,247.9,165.8,186.3,164.9,199.2,140.7]],[186.1,248,164.9,166.3,[186.1,165.3,186.3,164.9,247.9,165.8,248,166.3]],[245.1,257.5,141.7,166.5,[257.5,141.7,257,166.5,248,166.3,245.1,151.4]],[106.3,200.3,-339.2,-279.2,[123.3,-326.2,123.5,-291.5,200.3,-292,200,-280.1,106.3,-279.2,106.5,-338.9,153.2,-339.2,153.3,-326.4]],[234.3,261.9,57.6,75.4,[234.3,62.4,234.3,57.8,261.9,57.6,261.9,75.3,254.1,75.4,254.1,68.4,244.3,68.3,244.4,62.3]],[229.8,262.1,99.8,118.8,[254.1,99.8,262,100,262.1,118.6,229.9,118.8,229.8,112.8,236.5,112.7,236.4,107.5,254,107.6]],[-247.9,-226.8,-241.3,-205.8,[-227.4,-241.3,-227.4,-237.2,-226.9,-237.2,-226.8,-205.9,-243.9,-205.8,-247.8,-206.8,-247.9,-233.1,-246.1,-233.1,-246.1,-241.3]],[-241.1,-232.9,-232.2,-211.3,[-241.1,-232,-233.3,-232.2,-232.9,-211.4,-240.7,-211.3]],[-245.7,-227.2,-206.3,-201.3,[-227.2,-201.4,-245.7,-201.3,-245.7,-206.3,-243.9,-205.8,-227.4,-205.9]],[-256.2,-235.8,-1,18.3,[-235.8,-1,-235.9,18.3,-254.2,18.2,-254.2,16.3,-256.2,16.3,-256.1,1.1,-254.1,1.1,-254.1,-.8]],[-252.2,-225.7,-19,37,[-226.1,-17.4,-226.1,-9.5,-244.2,-9.5,-244.2,-.9,-226,-1,-225.7,13.4,-225.7,18.3,-244.1,18.3,-244.1,27.1,-225.7,27,-225.7,35.3,-235.9,35.3,-235.9,36.4,-235.9,36.9,-248.8,37,-248.9,36.5,-248.9,35.5,-252.2,35.5,-252.2,-17.6,-249,-17.6,-249,-18.6,-248.9,-19,-236.3,-19,-236.2,-18.5,-236.3,-17.4]],[-235.9,-225.7,35.3,36.4,[-235.9,36.4,-235.9,35.3,-225.7,35.3,-225.7,36.4]],[-248.8,-235.9,38.6,39.5,[-248.8,38.6,-235.9,38.6,-235.9,39.5,-248.8,39.5]],[-236.2,-226.1,-19.5,-18.4,[-226.1,-19.4,-226.1,-18.4,-236.2,-18.5,-236.2,-19.5]],[-236.3,-226.1,-18.5,-17.4,[-226.1,-18.4,-226.1,-17.4,-236.3,-17.4,-236.2,-18.5]],[-236.3,-226.1,-20.5,-19.4,[-226.1,-20.5,-226.1,-19.4,-236.2,-19.5,-236.3,-20.5]],[-256.2,-255.2,-19.6,-.8,[-255.2,-.8,-256.1,-.8,-256.2,-19.6,-255.2,-19.6]],[-236.3,-226.1,-21.5,-20.5,[-236.3,-20.5,-236.3,-21.5,-226.1,-21.5,-226.1,-20.5]],[-248.9,-236.3,-21.5,-20.6,[-248.9,-20.6,-248.9,-21.5,-236.3,-21.5,-236.3,-20.7]],[-256.2,-255.2,18.2,37.4,[-255.2,18.2,-255.2,37.4,-256.2,37.4,-256.2,18.2]],[-255.3,-242.4,.7,15.7,[-242.4,.7,-242.4,15.7,-255.3,15.7,-255.3,.7]],[-235.9,-225.7,36.4,37.4,[-235.9,37.4,-235.9,36.9,-235.9,36.4,-225.7,36.4,-225.7,37.4]],[-235.9,-225.7,37.4,38.5,[-225.7,37.4,-225.7,38.5,-235.9,38.5,-235.9,37.8,-235.9,37.4]],[-235.9,-225.7,38.5,39.5,[-225.7,38.5,-225.7,39.5,-235.9,39.5,-235.9,38.6]],[-253.2,-249,-18.6,-.8,[-252.2,-.9,-253.2,-.8,-253.2,-18.6,-249,-18.6,-249,-17.6,-252.2,-17.6]],[-248.9,-236.3,-20.7,-19.8,[-236.3,-19.9,-248.9,-19.8,-248.9,-20.6,-236.3,-20.7]],[-253.2,-248.9,18.2,36.5,[-252.2,18.3,-252.2,35.5,-248.9,35.5,-248.9,36.5,-253.2,36.5,-253.2,18.2]],[-248.8,-235.9,37.8,38.6,[-248.8,37.8,-235.9,37.8,-235.9,38.6,-248.8,38.6]],[-248.9,-236.2,-19.9,-19,[-236.2,-19.5,-236.3,-19,-248.9,-19,-248.9,-19.8,-236.3,-19.9]],[-248.9,-235.9,36.9,37.8,[-248.9,37.5,-248.8,37,-235.9,36.9,-235.9,37.8,-248.8,37.8]],[-254.2,-248.8,18.2,37.5,[-253.2,18.2,-253.2,36.5,-248.9,36.5,-248.8,37,-248.9,37.5,-254.2,37.4,-254.2,18.2]],[-254.2,-248.9,-19.6,-.8,[-253.2,-.8,-254.1,-.8,-254.2,-19.6,-249,-19.5,-248.9,-19,-249,-18.6,-253.2,-18.6]],[-255.2,-249,-20.6,-.8,[-255.2,-.8,-255.2,-20.6,-249,-20.5,-249,-19.5,-254.2,-19.6,-254.2,-.8]],[-255.2,-248.8,18.2,38.4,[-254.2,37.4,-248.9,37.5,-248.8,37.8,-248.9,38.4,-255.2,38.4,-255.2,18.2,-254.2,18.2]],[225.6,254.7,-80.9,-60.6,[225.6,-80.4,252.7,-80.9,254.5,-79.2,254.7,-62.8,253,-61,225.8,-60.6,225.6,-77.1]],[225.6,252.7,-87.4,-80.4,[225.6,-80.4,225.6,-81.9,226.7,-81.9,226.7,-85.1,230.1,-85.2,230.1,-87.1,250.5,-87.4,250.5,-85.4,252.7,-85.4,252.7,-80.9]],[225.8,253.1,-61,-53.9,[253,-61,253.1,-56.4,250.9,-56.3,251,-54.3,230.6,-53.9,230.5,-55.8,227.1,-55.7,227,-59,225.9,-59,225.8,-60.6]],[201.7,261.6,-98.6,-43.3,[226,-45.4,255.7,-45.6,255.5,-50.4,258.7,-50.4,258.6,-92,254.9,-92.1,254.9,-96.3,201.7,-95.8,201.7,-97.8,260.8,-98.6,261.6,-43.8,226,-43.3]],[225.5,250.5,-94,-81.9,[225.6,-81.9,225.5,-87,227.2,-87,227.1,-92.2,229.9,-92.3,229.9,-93.7,250.4,-94,250.5,-89.7,230.1,-89.3,230.1,-85.2,226.7,-85.1,226.7,-81.9]],[225.8,251.1,-59,-47.4,[227,-59,227.1,-55.7,230.5,-55.8,230.6,-51.7,251,-52.1,251.1,-47.8,230.6,-47.4,230.6,-48.8,227.7,-48.7,227.6,-53.9,226,-53.9,225.8,-57.3,225.9,-59]],[201.7,258.7,-96.3,-45.4,[201.7,-95.8,254.9,-96.3,254.9,-92.1,258.6,-92,258.7,-50.4,255.5,-50.4,255.7,-45.6,226,-45.4,226,-53.9,227.6,-53.9,227.7,-48.7,230.6,-48.8,230.6,-47.4,251.1,-47.8,251.1,-49.4,253.5,-49.5,256,-51.7,255.9,-56.4,256.8,-56.3,256.5,-85.4,255.4,-85.4,255.5,-90.2,252.9,-92.3,250.4,-92.4,250.4,-94,229.9,-93.7,229.9,-92.3,227.1,-92.2,227.2,-87,225.5,-87,225.6,-81.9,225.6,-80.4,225.6,-77.1,202,-76.8]],[230.1,250.5,-89.7,-87.1,[230.1,-87.1,230.1,-89.3,250.5,-89.7,250.5,-87.4]],[230.6,251,-54.3,-51.7,[251,-54.3,251,-52.1,230.6,-51.7,230.6,-53.9]],[228.2,254.7,-77.5,-63.9,[254.6,-74.3,254.7,-67.7,251.5,-64.3,228.3,-63.9,228.2,-77.1,251.3,-77.5]],[250.9,256,-56.4,-49.4,[255.9,-56.4,256,-51.7,253.5,-49.5,251.1,-49.4,251,-54.3,250.9,-56.3,253.1,-56.4]],[253,256.8,-67.7,-56.3,[256.6,-67.7,256.8,-56.3,255.9,-56.4,253.1,-56.4,253,-61,254.7,-62.8,254.7,-67.7]],[197.2,225.6,-10.7,9,[221.9,-5.7,222,8.8,219.3,8.8,197.2,9,197.2,-9.8,225.6,-10.7]],[150,186.2,-12.7,9.1,[184.5,1.9,163.2,1.9,163.2,3.9,150,3.9,150,-12.7,186.2,-12.7,186.2,9.1,184.5,9.1,184.5,7.2]],[149.9,186.2,-17.9,9.1,[149.9,9.1,150,-17.8,184.5,-17.9,184.4,-13.3,186.2,-13.3,186.2,-12.7,186.2,7.2,184.5,7.2,184.5,9.1]],[163.2,184.5,1.9,3.9,[163.2,3.9,163.2,1.9,184.5,1.9,184.5,3.9]],[87.8,123.2,34.2,37,[89.4,34.2,89.3,35.4,118.6,35.4,118.6,34.2,123.2,34.2,123.2,37,87.8,37,87.9,34.2]],[89.4,123.2,9.1,34.2,[113,13,123.2,12.9,123.2,34.2,89.4,34.2,89.4,26.2,93.1,26.2,93.1,18.8,97.4,18.8,97.4,9.1,113,9.1]],[87.8,98.3,37,39.2,[87.8,37,98.3,37,98.3,39.2,87.8,39.2]],[94.3,118.6,34.2,35.4,[118.6,34.2,118.6,35.4,94.3,35.4,94.3,34.2]],[98.3,123.2,37,39.2,[98.3,39.2,98.3,37,123.2,37,123.2,39.2]],[113,123.2,9,13,[113,13,113,9.1,123.2,9,123.2,12.9]],[87.8,97.4,9.1,21.7,[87.9,21.7,87.8,9.1,97.4,9.1,97.4,18.8,93.1,18.8,93.1,21.7]],[87.9,93.1,21.7,34.2,[93.1,26.2,89.4,26.2,89.4,34.2,87.9,34.2,87.9,21.7,93.1,21.7]],[93.1,118.5,18.8,30.6,[118.5,18.8,118.4,30.6,93.1,30.6,93.1,18.8]],[-41.9,-12.5,57.7,118.9,[-14,117.3,-14.2,59.7,-41.9,59.8,-41.9,57.8,-12.7,57.7,-12.5,118.8,-34,118.9,-34,117.4]],[-311.8,-293.5,9.3,26.6,[-293.5,9.3,-293.5,24,-297.9,24.1,-297.9,26.6,-302.1,26.6,-302.1,24.3,-311.8,24.3,-311.8,9.3]],[-229.7,-220,-156.3,-124.6,[-229.3,-124.6,-229.4,-126.5,-229.6,-153.7,-229.7,-156.2,-226.1,-156.3,-226.1,-149.7,-220.1,-149.6,-220,-142.2,-226.7,-142.2,-226.6,-124.6]],[-256.7,-252.1,-156.3,-124.2,[-256.6,-124.2,-256.7,-156.3,-253.8,-156.3,-253.4,-132.9,-252.2,-132.9,-252.1,-124.3]],[122.4,149.7,-47,-45.7,[149.7,-47,149.6,-45.9,122.4,-45.7,122.4,-46.8]],[122.4,149.7,-44.8,-43.5,[149.7,-43.7,122.5,-43.5,122.4,-44.6,149.7,-44.8]],[121.7,122.4,-63.9,-46.8,[121.8,-46.8,121.7,-63.9,122.3,-63.9,122.4,-46.8]],[149.5,150.3,-64.2,-47,[149.7,-47,149.5,-64.1,150.1,-64.2,150.3,-47]],[122.4,149.7,-45.9,-44.6,[149.6,-45.9,149.7,-44.8,122.4,-44.6,122.4,-45.7]],[122.3,149.7,-64.1,-46.8,[149.7,-47,122.4,-46.8,122.3,-63.9,149.5,-64.1]],[121.8,150.3,-43.7,-40.2,[150.3,-40.5,121.9,-40.2,121.8,-43.5,149.7,-43.7,150.3,-43.7]],[26.4,76.1,-169.7,-160.4,[41.4,-164.9,26.4,-164.9,26.4,-167.4,26.6,-168,27.1,-168.6,27.8,-169.1,28.7,-169.6,76.1,-169.7,76.1,-160.6,41.4,-160.4]],[41.3,80.3,-181.1,-150.6,[80.3,-181.1,80.3,-154,55.3,-154,55.3,-150.6,41.3,-150.6,41.4,-156.6,76.1,-156.8,76.1,-169.7,76,-172.9,65.9,-173,66,-181.1]],[37.9,80.3,-181.1,-150.6,[80.3,-181.1,80.3,-154,55.3,-154,55.3,-150.6,41.3,-150.6,41.4,-156.6,76.1,-156.8,76.1,-169.7,76,-172.9,38,-173,37.9,-181.1]],[22.9,76.1,-173,-164.9,[28.7,-169.6,27.8,-169.1,27.1,-168.6,26.6,-168,26.4,-167.4,26.4,-164.9,22.9,-164.9,22.9,-169.1,23.3,-170.5,24,-171.5,24.9,-172.3,25.9,-172.7,27.1,-173,76,-172.9,76.1,-169.7]],[17.4,38,-181.8,-150.5,[27.1,-173,25.9,-172.7,24.9,-172.3,24,-171.5,23.3,-170.5,22.9,-169.1,22.9,-164.9,22.4,-164.9,22.4,-150.5,17.6,-150.6,17.6,-170.2,17.4,-171.8,17.5,-173.4,17.6,-174.2,18.1,-175.7,18.4,-176.4,19.3,-177.8,20.3,-179,20.9,-179.5,21.5,-180,22.9,-180.8,24.4,-181.4,25.9,-181.7,26.7,-181.8,28.3,-181.7,29.1,-181.6,30.6,-181.1,37.9,-181.1,38,-173]],[41.4,76.1,-160.6,-156.6,[76.1,-160.6,76.1,-156.8,41.4,-156.6,41.4,-160.4]],[22.4,41.4,-164.9,-150.5,[22.9,-164.9,41.4,-164.9,41.3,-150.6,22.4,-150.5,22.4,-164.9]],[-43.8,-16.4,-311,-287.4,[-42,-311,-16.7,-310.8,-16.4,-291.1,-23.1,-291.1,-23.1,-288,-29.9,-287.4,-34.7,-288,-38.8,-289,-43.8,-291.2,-41.6,-304.3]],[-44.6,-41.6,-311,-292,[-43.6,-292,-44.6,-311,-42,-311,-41.6,-304.3]],[-23.1,-16.4,-291.1,-288,[-23.1,-291.1,-16.4,-291.1,-16.4,-288,-23.1,-288]],[-33.9,-26.2,-306,-296.5,[-26.3,-306,-26.2,-296.5,-33.9,-296.5,-33.9,-306]],[-41.5,-23.1,-290.1,-282,[-23.1,-288,-23.2,-282,-37.2,-282.2,-37.1,-287.4,-41.5,-287.6,-41.3,-290.1,-38.8,-289,-34.7,-288,-29.9,-287.4]],[221.1,259.1,138.2,199.4,[221.1,192.5,251.6,193,252.1,166.4,257,166.5,257.5,141.7,238.5,141.4,238.4,138.2,259.1,138.2,258.7,199.3,221.1,199.4]],[128.2,238.5,138,199.5,[128.2,138,238.4,138.2,238.5,141.4,186.6,140.5,186.1,165.3,182.4,165.2,181.9,191.8,221.1,192.5,221.1,199.4,128.3,199.5]],[-255.6,-212.7,156.3,192.9,[-253,168,-215.8,168.1,-215.8,157.6,-212.7,157.6,-212.8,192.9,-255.6,192.9,-255.5,156.3,-253,156.3]],[-253,-230.2,137.1,168.1,[-252.9,137.1,-230.2,137.1,-230.3,168.1,-253,168]],[-230.3,-215.8,137.1,168.1,[-230.2,137.1,-215.8,137.1,-215.8,168.1,-230.3,168.1]],[-104.6,-79.7,227.5,255.8,[-104.6,227.7,-79.9,227.5,-79.7,255.7,-95.8,255.8,-104.5,255.6]],[-104.5,-95.7,255.6,288.5,[-104.5,255.6,-95.8,255.8,-95.7,288.5,-104.3,288.4]],[-173.4,-121.1,253.4,275.8,[-169.6,254.4,-169.6,253.4,-155.2,253.4,-155.2,254.4,-121.1,254.3,-121.1,274.7,-155.3,274.8,-155.3,275.8,-169.7,275.8,-169.7,274.8,-173.4,274.8,-173.4,254.4]],[-121.1,-117.5,259.8,269.3,[-121.1,259.8,-117.5,259.8,-117.5,269.2,-121.1,269.3]],[-173.4,-121.1,274.7,285.3,[-173.4,285.3,-173.4,274.8,-169.7,274.8,-169.7,275.8,-155.3,275.8,-155.3,274.8,-121.1,274.7,-121.1,285.3]],[-17.2,-13.9,235.1,256.2,[-17.2,256.1,-16.9,235.2,-13.9,235.1,-13.9,256.2]],[-33,-16.9,229.1,232.3,[-33,229.1,-16.9,229.1,-16.9,230.5,-32.8,232.3]],[-16.9,-13.9,230.1,235.2,[-16.9,235.2,-16.9,230.5,-14,230.1,-13.9,235.1]],[-40.1,-13.8,256.1,289.4,[-17.2,256.1,-13.9,256.2,-13.8,289.1,-40.1,289.4,-40.1,287.8,-17.5,284.7]],[-40.2,-16.9,230.5,287.8,[-32.8,232.3,-16.9,230.5,-17.5,284.7,-40.1,287.8,-40.2,233.3]],[-50,-32.8,229.1,289.1,[-40.1,287.8,-49.9,289.1,-50,259.5,-49.7,234.8,-49.7,229.7,-33,229.1,-32.8,232.3,-40.2,233.3]],[-56.9,-49.7,234.8,259.6,[-50,259.5,-54.4,259.6,-56.9,234.8,-49.7,234.8]],[-317.2,-286.9,-70.3,-39.9,[-317.2,-39.9,-317.2,-54,-306.3,-54,-306.3,-70.2,-286.9,-70.3,-286.9,-40.1]],[292.3,313.6,16.9,39.2,[298.1,32.3,305.9,32.3,305.9,36.4,313.6,36.5,313.6,39.2,292.3,39.1,292.4,16.9,298.1,17]],[-75.4,-28.4,57.8,118.9,[-75.3,108.6,-72.1,108.6,-72.2,86.1,-71,80.4,-71.2,74.7,-70.6,69.7,-75.4,69.7,-75.4,57.8,-41.9,57.8,-41.9,75,-28.4,75,-28.4,81.6,-32.8,81.6,-32.8,88.7,-28.4,88.7,-28.4,103.5,-31.8,103.5,-34,103.5,-34,115.6,-34,117.4,-34,118.9,-75.3,118.9]],[20.3,71.9,310,343.6,[71.9,335.1,69.1,335.9,62.5,313,23.3,313.3,23.6,343.6,20.5,343.6,20.3,310.3,64.8,310]],[23.3,69.1,313,343.6,[69.1,335.9,66.4,336.6,60.5,315.7,26,315.9,26.2,343.6,24.7,343.6,23.6,343.6,23.3,313.3,62.5,313]],[18.3,73.9,308,343.6,[73.9,334.6,71.9,335.1,64.8,310,20.3,310.3,20.5,343.6,18.5,343.6,18.3,308.3,66.3,308]],[-296.7,-287,-165.4,-146.7,[-296.7,-165.4,-287.1,-165.4,-287,-146.7,-296.7,-146.7]],[-300.8,-287,-146.7,-119.8,[-299.6,-126.7,-299.6,-145.8,-296.7,-145.8,-296.7,-146.7,-287,-146.7,-287,-119.9,-300.8,-119.8,-300.7,-126.7]],[219.3,222.3,8.8,26,[219.4,26,219.3,8.8,222,8.8,222.3,25.9]],[-112.1,-104.6,227.7,232.3,[-104.6,232.2,-112,232.3,-112.1,227.7,-107.4,227.7,-104.6,227.7]],[-69.3,-61,-21.1,-5.1,[-61,-5.1,-69.3,-5.1,-61,-21.1,-61.1,-15.6]],[-142.1,-126.5,-150.2,-127.1,[-142.1,-150.2,-126.6,-150.2,-126.5,-127.2,-142.1,-127.1]],[-62.3,-51.9,139.7,168.3,[-62.2,168.3,-62.3,139.8,-52,139.7,-51.9,168.2]],[-45.3,-12.4,137.6,155.3,[-15.5,137.6,-12.4,140.7,-12.4,155.3,-13.4,155.3,-13.4,145.5,-19.6,145.6,-19.6,146.2,-20.4,146.2,-20.4,139.4,-45.3,139.6,-45.3,137.8]],[-57.3,-45.3,137.8,139.7,[-45.3,139.6,-57.3,139.7,-57.3,137.8,-45.3,137.8]],[-34.7,-11.3,179.2,199.8,[-34.7,195.2,-26.5,195.1,-26.2,195.3,-20.7,198.5,-18.9,194.5,-17.3,190.1,-15.9,185.5,-15.2,182.3,-14.6,179.2,-13.8,180.1,-13.2,180.9,-12.5,182,-12,183.1,-11.6,184.2,-11.4,185.4,-11.3,187.2,-11.5,188.6,-11.8,190,-12.4,191.3,-13.2,192.7,-14.2,194.1,-15.4,195.4,-16.5,196.6,-18.4,198,-20.3,198.9,-21.9,199.5,-23.3,199.8,-24.9,199.8,-26.7,199.6,-28.5,199.2,-30.1,198.6,-31.8,197.8,-33.3,196.6]],[-49.5,-19.6,146.2,195.3,[-19.6,146.2,-19.8,172.3,-19.9,174.8,-20.2,177.3,-21,181.2,-21.7,184.5,-23.4,189,-24.7,192.3,-26.2,195.3,-49.5,181.7,-48,179.1,-46.9,176.4,-46,173.1,-45.6,169.6,-45.9,146.4]],[-52,-13.4,139.4,198.5,[-13.4,155.3,-13.6,170.7,-13.9,174.7,-14.2,176.9,-15.2,182.3,-15.9,185.5,-17.3,190.1,-18.9,194.5,-20.7,198.5,-26.2,195.3,-26.5,195.1,-34.7,195.2,-47.5,195.1,-47.5,194.4,-48,194.6,-48.5,193.6,-48.9,192.6,-49.3,191.3,-50,188,-50.8,183.1,-51.5,178.6,-51.9,175.3,-52,139.7,-20.4,139.4,-20.4,146.2,-19.6,146.2,-19.6,145.6,-13.4,145.5]],[-51.9,-47.5,175.3,195.1,[-51.5,178.6,-50.8,183.1,-50,188,-49.3,191.3,-48.9,192.6,-48.5,193.6,-48,194.6,-47.5,194.4,-47.5,195.1,-51.9,195.1,-51.9,175.3]]];var Zr=class{constructor(){this.positions=[],this.normals=[],this.uvs=[],this.indices=[]}addQuad(e,t,n,s,r,a,o,l,c,h,d,u,f){let m=this.positions.length/3;this.positions.push(e,t,n,e,r,n,s,r,a,s,t,a),this.normals.push(o,l,c,o,l,c,o,l,c,o,l,c),this.uvs.push(h,d,h,f,u,f,u,d),this.indices.push(m,m+1,m+2,m,m+2,m+3)}addRoofPoly(e,t){if(e.length<3)return;let n=e.map(a=>new Ee(a[0],a[1])),s=pi.triangulateShape(n,[]),r=this.positions.length/3;for(let a of e)this.positions.push(a[0],t,a[1]),this.normals.push(0,1,0),this.uvs.push(a[0]*.08,a[1]*.08);for(let[a,o,l]of s)this.indices.push(r+a,r+l,r+o)}addBox(e,t,n,s,r,a,o=.04){let l=s*.5,c=a*.5,h=t+r,d=e-l,u=e+l,f=n-c,m=n+c;this.addQuad(d,t,f,u,h,f,0,0,-1,0,0,s*o,r*o),this.addQuad(u,t,f,u,h,m,1,0,0,0,0,a*o,r*o),this.addQuad(u,t,m,d,h,m,0,0,1,0,0,s*o,r*o),this.addQuad(d,t,m,d,h,f,-1,0,0,0,0,a*o,r*o);let _=this.positions.length/3;this.positions.push(d,h,f,u,h,f,u,h,m,d,h,m),this.normals.push(0,1,0,0,1,0,0,1,0,0,1,0),this.uvs.push(0,0,1,0,1,1,0,1),this.indices.push(_,_+2,_+1,_,_+3,_+2)}toBufferGeometry(){let e=new bt;return e.setAttribute("position",new ut(this.positions,3)),e.setAttribute("normal",new ut(this.normals,3)),e.setAttribute("uv",new ut(this.uvs,2)),e.setIndex(this.indices),e.computeBoundingSphere(),e}};function b0(i,e){let t=new Mt;t.name="ManhattanCity";let n=e.styles.map(()=>new Zr),s=new Zr,r=new Zr,a=[28,30,26,28,22,30],o=[28.8,28.8,28,32,24.5,32],l=[],c=[];for(let u=0;u<nh.length;u++){let[f,m,_,p,g]=nh[u],y=g.length/2;if(y<3)continue;let S=[],v=1e9,w=-1e9,T=1e9,x=-1e9,E=0,I=0;for(let q=0;q<y;q++){let Q=g[q*2],k=g[q*2+1];S.push([Q,k]),Q<v&&(v=Q),Q>w&&(w=Q),k<T&&(T=k),k>x&&(x=k),E+=Q,I+=k}E/=y,I/=y;let R=Math.min(p,n.length-1),L=n[R],D=a[R],U=o[R],B=m<.8&&_-m>8&&Math.abs(E)<220&&I>-290&&I<290,V=B?5.2:m,J=f%17*.13;for(let q=0;q<y;q++){let[Q,k]=S[q],[he,W]=S[(q+1)%y],H=he-Q,ne=W-k,de=Math.hypot(H,ne);if(de<.05)continue;let ce=ne/de,se=-H/de;if(B){let Se=J,qe=J+de/22;s.addQuad(Q,0,k,he,5.2,W,ce,0,se,qe,0,Se,1)}if(_>V+.1){let Se=J,qe=J+de/D,_e=V/U,Ve=_/U;L.addQuad(Q,V,k,he,_,W,ce,0,se,Se,_e,qe,Ve)}J+=de/D}r.addRoofPoly(S,_);let G=w-v,z=x-T;if(G>14&&z>14&&_>18&&_<235){let q=Math.min(G*.42,16),Q=Math.min(z*.42,16),k=_>90?5.5:3.2;r.addBox(E,_,I,q,k,Q)}_>=15&&_<=58&&G>11&&z>11&&f%5===0&&Math.abs(E)>35&&l.push([E+G*.15,_,I-z*.12]),_>=145&&c.push([E,_+6.5,I])}for(let u=0;u<n.length;u++){if(n[u].positions.length===0)continue;let f=new be(n[u].toBufferGeometry(),e.styles[u]);f.castShadow=!0,f.receiveShadow=!0,t.add(f)}if(s.positions.length>0){let u=new be(s.toBufferGeometry(),e.storefrontMat);u.receiveShadow=!0,t.add(u)}if(r.positions.length>0){let u=new be(r.toBufferGeometry(),e.roofMat);u.castShadow=!0,u.receiveShadow=!0,t.add(u)}if(l.length>0){let u=new Le({color:6046512,roughness:.9,metalness:.08}),f=new Ke(1.75,1.75,3.6,10),m=new Ui(1.9,1.4,10),_=new Ke(.18,.22,2.5,5),p=new Rt(f,u,l.length),g=new Rt(m,u,l.length),y=new Rt(_,new Le({color:2500654,roughness:.7,metalness:.6}),l.length),S=new Ct;l.forEach(([v,w,T],x)=>{S.position.set(v,w+4,T),S.updateMatrix(),p.setMatrixAt(x,S.matrix),S.position.set(v,w+6.5,T),S.updateMatrix(),g.setMatrixAt(x,S.matrix),S.position.set(v,w+1.25,T),S.updateMatrix(),y.setMatrixAt(x,S.matrix)}),p.instanceMatrix.needsUpdate=!0,g.instanceMatrix.needsUpdate=!0,y.instanceMatrix.needsUpdate=!0,t.add(p,g,y)}let h=new je({color:new ie(4,.12,.12)}),d=[];if(c.length>0){let u=new Nt(.65,8,6);for(let[f,m,_]of c){let p=new be(u,h);p.position.set(f,m,_),t.add(p),d.push(p)}}return i.add(t),{group:t,update(u){let f=.25+.75*Math.pow(.5+.5*Math.sin(u*2.2),3);h.color.setRGB(4.5*f,.1*f,.1*f)}}}function zm(){let e=document.createElement("canvas");e.width=512,e.height=512;let t=e.getContext("2d");t.fillStyle="#1b1d22",t.fillRect(0,0,512,512);let n=4219,s=()=>(n=n*1664525+1013904223>>>0,n/4294967296);for(let a=0;a<16e3;a++){let o=s()*512,l=s()*512,c=18+Math.floor(s()*26);t.fillStyle=`rgb(${c},${c+1},${c+3})`,t.fillRect(o,l,2,2)}t.strokeStyle="rgba(8,9,12,0.55)",t.lineWidth=1.5;for(let a=0;a<14;a++){t.beginPath();let o=s()*512,l=s()*512;t.moveTo(o,l);for(let c=0;c<5;c++)o+=(s()-.5)*60,l+=(s()-.5)*60,t.lineTo(o,l);t.stroke()}let r=new Lt(e);return r.wrapS=Jt,r.wrapT=Jt,r.repeat.set(68,74),r.colorSpace=yt,r.anisotropy=8,r}function km(){let e=document.createElement("canvas");e.width=512,e.height=512;let t=e.getContext("2d");t.fillStyle="#2d3038",t.fillRect(0,0,512,512),t.strokeStyle="rgba(18, 20, 26, 0.55)",t.lineWidth=2;let n=64;for(let o=0;o<=512;o+=n)t.beginPath(),t.moveTo(o,0),t.lineTo(o,512),t.stroke(),t.beginPath(),t.moveTo(0,o),t.lineTo(512,o),t.stroke();let s=8831,r=()=>(s=s*1664525+1013904223>>>0,s/4294967296);for(let o=0;o<512;o+=n)for(let l=0;l<512;l+=n){let c=38+Math.floor(r()*14);t.fillStyle=`rgba(${c},${c+2},${c+6},0.45)`,t.fillRect(o+2,l+2,n-4,n-4)}for(let o=0;o<6500;o++){let l=35+Math.floor(r()*32);t.fillStyle=`rgb(${l},${l+1},${l+4})`,t.fillRect(r()*512,r()*512,2,2)}for(let o=0;o<160;o++){let l=r()*512,c=r()*512;t.fillStyle=r()<.5?"rgba(210,220,235,0.45)":"rgba(240,210,165,0.38)",t.beginPath(),t.arc(l,c,1.8+r()*1.4,0,Math.PI*2),t.fill()}let a=new Lt(e);return a.wrapS=Jt,a.wrapT=Jt,a.repeat.set(.14,.14),a.colorSpace=yt,a.anisotropy=8,a}function Gm(){let e=document.createElement("canvas");e.width=256,e.height=256;let t=e.getContext("2d");t.fillStyle="#4a4d54",t.fillRect(0,0,256,256);let n=1337,s=()=>(n=n*1664525+1013904223>>>0,n/4294967296);for(let a=0;a<4500;a++){let o=58+Math.floor(s()*28);t.fillStyle=`rgb(${o},${o},${o+2})`,t.fillRect(s()*256,s()*256,2,2)}t.strokeStyle="rgba(20,22,26,0.6)",t.lineWidth=2;for(let a=0;a<=256;a+=64)t.beginPath(),t.moveTo(a,0),t.lineTo(a,256),t.stroke(),t.beginPath(),t.moveTo(0,a),t.lineTo(256,a),t.stroke();let r=new Lt(e);return r.wrapS=Jt,r.wrapT=Jt,r.colorSpace=yt,r.anisotropy=8,r}function sh(i,e,t=!1){i.onBeforeCompile=n=>{n.uniforms.uTime=e.uTime,n.uniforms.uWetness=e.uWetness,n.uniforms.uRain=e.uRain,n.uniforms.uNeonScale=e.uNeonScale,n.vertexShader=n.vertexShader.replace("#include <common>",`#include <common>
         varying vec3 vWorldPos;`).replace("#include <worldpos_vertex>",`#include <worldpos_vertex>
         vWorldPos = (modelMatrix * vec4(transformed, 1.0)).xyz;`),n.fragmentShader=n.fragmentShader.replace("#include <common>",`#include <common>
         uniform float uTime;
         uniform float uWetness;
         uniform float uRain;
         uniform float uNeonScale;
         varying vec3 vWorldPos;

         float gHash(vec2 p) {
           p = fract(p * vec2(127.1, 311.7));
           p += dot(p, p + 34.5);
           return fract(p.x * p.y);
         }
         float gNoise(vec2 p) {
           vec2 i = floor(p);
           vec2 f = fract(p);
           f = f * f * (3.0 - 2.0 * f);
           return mix(
             mix(gHash(i), gHash(i + vec2(1.0, 0.0)), f.x),
             mix(gHash(i + vec2(0.0, 1.0)), gHash(i + vec2(1.0, 1.0)), f.x),
             f.y
           );
         }

         // Sum vibrant wet-street billboard reflection pools right below real Times Square landmarks!
         vec3 timesSquareNeonReflections(vec2 p, vec3 viewDir, float puddle) {
           // Stretch slightly along view ray on wet ground for authentic anisotropic sheen!
           vec2 q = p + viewDir.xz * (2.5 + 3.5 * puddle);
           vec3 sum = vec3(0.0);

           // 1. TKTS Red Steps & Two Times Square (Duffy Square ruby-red/crimson)
           float dTkts = length((q - vec2(-17.0, -166.0)) * vec2(0.038, 0.022));
           sum += vec3(1.5, 0.09, 0.22) * exp(-dTkts * dTkts * 1.4);

           // 2. 20 Times Square & TSX Broadway (46-47th East: cyan + magenta)
           float dTsx = length((q - vec2(12.0, -168.0)) * vec2(0.032, 0.022));
           float pulse1 = 0.5 + 0.5 * sin(uTime * 0.9);
           sum += mix(vec3(0.1, 0.78, 1.4), vec3(1.2, 0.2, 0.9), pulse1) * exp(-dTsx * dTsx * 1.4);

           // 3. Marriott Marquis Mega-Screen & 1540 Broadway (45-46th Bowtie core)
           float dMar = length((q - vec2(-12.0, -70.0)) * vec2(0.026, 0.017));
           float pulse2 = 0.5 + 0.5 * sin(uTime * 0.65 + 1.2);
           sum += mix(vec3(0.15, 0.55, 1.35), vec3(1.25, 0.62, 0.18), pulse2) * exp(-dMar * dMar * 1.3);

           float d1540 = length((q - vec2(13.0, -68.0)) * vec2(0.032, 0.020));
           sum += vec3(1.3, 0.35, 0.75) * exp(-d1540 * d1540 * 1.4);

           // 4. 44th-45th One Astor / Lion King / 1530 Broadway (warm amber-gold + magenta)
           float dAstor = length((q - vec2(4.0, 14.0)) * vec2(0.028, 0.018));
           sum += vec3(1.35, 0.72, 0.12) * exp(-dAstor * dAstor * 1.35);

           // 5. 43rd-44th Paramount / ABC / Armed Forces (red-white-blue & cyan)
           float d43 = length((q - vec2(12.0, 96.0)) * vec2(0.028, 0.018));
           sum += vec3(0.32, 0.75, 1.3) * exp(-d43 * d43 * 1.4);

           // 6. Nasdaq Cylindrical Tower (4 Times Square: unmistakable electric cyan-blue!)
           float dNasdaq = length((q - vec2(42.0, 142.0)) * vec2(0.026, 0.022));
           sum += vec3(0.08, 0.72, 1.55) * exp(-dNasdaq * dNasdaq * 1.35);

           // 7. One Times Square & 3 Times Square (42nd-43rd: hot crimson/gold/cyan)
           float dOne = length((q - vec2(18.0, 152.0)) * vec2(0.028, 0.020));
           float pulse3 = 0.5 + 0.5 * sin(uTime * 1.1 + 2.4);
           sum += mix(vec3(1.4, 0.18, 0.45), vec3(1.35, 0.85, 0.18), pulse3) * exp(-dOne * dOne * 1.3);

           float dThree = length((q - vec2(-4.0, 178.0)) * vec2(0.030, 0.022));
           sum += vec3(1.15, 0.55, 0.15) * exp(-dThree * dThree * 1.45);

           // Subtle shimmer ripple along wet asphalt
           float ripple = 0.86 + 0.14 * sin(p.x * 2.1 + p.y * 1.3 + uTime * 2.2);
           return sum * ripple;
         }`).replace("#include <roughnessmap_fragment>",`#include <roughnessmap_fragment>
         float nPuddle = gNoise(vWorldPos.xz * 0.085) * 0.65 + gNoise(vWorldPos.xz * 0.24 + 7.3) * 0.35;
         float puddleMask = smoothstep(0.42, 0.72, nPuddle) * uWetness;
         // Raindrop ripple shimmer inside puddles
         float rainWave = 0.0;
         if (uRain > 0.02) {
           vec2 rCell = fract(vWorldPos.xz * 1.15) - 0.5;
           float rSeed = gHash(floor(vWorldPos.xz * 1.15));
           float rPhase = fract(uTime * 1.9 + rSeed);
           float ring = abs(length(rCell) - rPhase * 0.46);
           rainWave = (1.0 - smoothstep(0.0, 0.055, ring)) * (1.0 - rPhase) * uRain * puddleMask;
         }
         float baseWetRough = ${t?"mix(0.68, 0.22, uWetness)":"mix(0.82, 0.28, uWetness)"};
         roughnessFactor = mix(baseWetRough, 0.045, puddleMask) + rainWave * 0.18;
         // Darken damp asphalt/granite physically (water absorption)
         diffuseColor.rgb *= mix(1.0, 0.62, uWetness * (0.45 + 0.55 * puddleMask));`).replace("#include <emissivemap_fragment>",`#include <emissivemap_fragment>
         vec3 vDir = normalize(cameraPosition - vWorldPos);
         float fres = pow(1.0 - max(dot(vDir, vec3(0.0, 1.0, 0.0)), 0.0), 3.4);
         // High-contrast wet puddle sheen: dry/rough patches stay dark charcoal granite, glossy puddles catch vivid neon streaks!
         float streakNoise = 0.55 + 0.45 * gNoise(vec2(vWorldPos.x * 0.45, vWorldPos.z * 0.14));
         float reflMask = uWetness * (0.04 + 0.68 * puddleMask * streakNoise) * (0.22 + 1.15 * fres);
         vec3 neonBounce = timesSquareNeonReflections(vWorldPos.xz, vDir, puddleMask);
         totalEmissiveRadiance += neonBounce * reflMask * uNeonScale * ${t?"0.28":"0.46"};`)}}function E0(i){let e=new Mt;e.name="GroundAndStreets";let t={uTime:{value:0},uWetness:{value:.78},uRain:{value:0},uNeonScale:{value:1}},n=zm(),s=new Le({map:n,roughness:.55,metalness:.15,envMapIntensity:1.4});sh(s,t,!1);let r=new Pt(760,820);r.rotateX(-Math.PI/2);let a=new be(r,s);a.position.set(0,0,-10),a.receiveShadow=!0,e.add(a);let o=Gm(),l=new Le({map:o,roughness:.75,metalness:.05,envMapIntensity:.85});sh(l,t,!0);let c=new Le({color:6448750,roughness:.72,metalness:.12}),d=It.crossStreets.map(ce=>({num:ce.num,z0:ce.z-ce.width*.5,z1:ce.z+ce.width*.5,z:ce.z,w:ce.width,oneway:ce.oneway})),u=It.avenues["8th"],f=It.avenues["7th"],m=It.avenues["6th"],_=[[-335,u.x-u.width*.5],[u.x+u.width*.5,f.x-f.width*.5],[f.x+f.width*.5,m.x-m.width*.5],[m.x+m.width*.5,335]],p=.16,g=[],y=(ce,se,Se,qe)=>{let _e=se-ce,Ve=qe-Se;if(_e<2||Ve<2)return;let Ye=new Ge(_e,p,Ve),ge=Ye.attributes.uv,ze=Ye.attributes.normal;for(let Xe=0;Xe<ge.count;Xe++)Math.abs(ze.getY(Xe))>.5&&ge.setXY(Xe,ge.getX(Xe)*(_e/4.8),ge.getY(Xe)*(Ve/4.8));Ye.translate((ce+se)*.5,p*.5,(Se+qe)*.5),g.push(Ye)},S=[[-355,d[0].z0]];for(let ce=0;ce<d.length-1;ce++)S.push([d[ce].z1,d[ce+1].z0]);S.push([d[d.length-1].z1,355]);for(let ce=0;ce<S.length;ce++){let[se,Se]=S[ce],qe=(se+Se)*.5;for(let _e=0;_e<_.length;_e++){let[Ve,Ye]=_[_e];if(_e===1&&qe<-191){let ge=-47+(qe- -191.1)/-78.5*-13;y(Ve,ge-6.2,se,Se),y(ge+6.2,Ye,se,Se);continue}if(_e===2&&qe>213){let ge=53.3+(qe-213.5)/84.6*23.2;y(Ve,ge-6.5,se,Se),y(ge+6.5,Ye,se,Se);continue}y(Ve,Ye,se,Se)}}let v=Kr(g),w=new be(v,l);w.receiveShadow=!0,e.add(w);let T=km(),x=new Le({map:T,roughness:.45,metalness:.25,envMapIntensity:1.35});sh(x,t,!0);let E=[[[-44,-185.6],[-5.5,-185.6],[-5.5,-117.2],[-34,-117.2]],[[-34,-105.8],[-5.5,-105.8],[-5.5,-37.2],[-21,-37.2]],[[11.1,-25.6],[26,-25.6],[34,42.9],[11.1,42.9]],[[11.1,53.8],[34,53.8],[46,122.6],[11.1,122.6]],[[11.1,133.5],[48,133.5],[56,204.2],[11.1,204.2]]],I=[];for(let ce of E){let se=new _s;se.moveTo(ce[0][0],-ce[0][1]);for(let qe=1;qe<ce.length;qe++)se.lineTo(ce[qe][0],-ce[qe][1]);se.closePath();let Se=new Sr(se);Se.rotateX(-Math.PI/2),Se.translate(0,.168,0),I.push(Se)}let R=new be(Kr(I),x);R.receiveShadow=!0,e.add(R);let L=new Le({color:14474722,roughness:.65,metalness:.05,polygonOffset:!0,polygonOffsetFactor:-2}),D=new Le({color:15116311,roughness:.62,metalness:.05,polygonOffset:!0,polygonOffsetFactor:-2}),U=new Le({color:1928515,roughness:.68,metalness:.05,polygonOffset:!0,polygonOffsetFactor:-1}),B=[],V=[],J=[],G=(ce,se,Se,qe,_e,Ve=.018)=>{let Ye=new Pt(qe,_e);Ye.rotateX(-Math.PI/2),Ye.translate(se,Ve,Se),ce.push(Ye)},z=[u,f,m];for(let ce of z){let se=ce.x,Se=ce.width*.5,qe=[-Se*.5,0,Se*.5];for(let _e of S){let Ve=_e[0]+6.5,Ye=_e[1]-6.5;if(!(Ye<=Ve)){for(let ge of qe)for(let ze=Ve;ze<Ye-2;ze+=7.2)G(B,se+ge,ze+1.5,.16,3);G(B,se-Se+.45,(_e[0]+_e[1])*.5,.14,_e[1]-_e[0]),G(B,se+Se-.45,(_e[0]+_e[1])*.5,.14,_e[1]-_e[0]),ce!==f&&G(J,se-Se+1.3,(_e[0]+_e[1])*.5,1.5,_e[1]-_e[0],.014)}}for(let _e of d){for(let Ye of[_e.z0-2.3,_e.z1+2.3])for(let ge=se-Se+1.1;ge<=se+Se-1.1;ge+=1.45)G(B,ge,Ye,.68,3.4);let Ve=ce.oneway>0?_e.z0-5.2:_e.z1+5.2;G(B,se,Ve,ce.width-1.4,.55);for(let Ye of[se-Se-2.3,se+Se+2.3])for(let ge=_e.z0+.9;ge<=_e.z1-.9;ge+=1.35)G(B,Ye,ge,3.4,.64)}}for(let ce of d)for(let se=0;se<_.length;se++){let[Se,qe]=_[se],_e=qe-Se;if(!(_e<12))if(ce.num===42){let Ve=(Se+qe)*.5;G(V,Ve,ce.z-.18,_e-9,.16),G(V,Ve,ce.z+.18,_e-9,.16);for(let Ye=Se+6;Ye<qe-8;Ye+=7.2)G(B,Ye+1.5,ce.z-4.4,3,.15),G(B,Ye+1.5,ce.z+4.4,3,.15)}else for(let Ve=Se+6;Ve<qe-8;Ve+=7.2)G(B,Ve+1.5,ce.z,2.8,.15)}e.add(new be(Kr(B),L)),e.add(new be(Kr(V),D)),J.length>0&&e.add(new be(Kr(J),U));let q=new Le({color:3883080,roughness:.42,metalness:.85}),Q=new Mt;Q.position.set(-6.8,.175,-90);let k=new be(new Ge(2.2,.02,5.2),new Le({color:526604,roughness:.9}));Q.add(k);for(let ce=-2.4;ce<=2.4;ce+=.18){let se=new be(new Ge(2.1,.03,.05),q);se.position.set(0,.015,ce),Q.add(se)}e.add(Q);let he=new Ke(.42,.42,.02,14),W=new Le({color:3093048,roughness:.55,metalness:.78}),H=[[.5,-145],[5.2,-92],[1.2,-55],[4.8,-8],[.8,35],[5,82],[1.4,152],[4.5,190],[-18,212],[28,215],[-22,-111],[24,-111],[-22,-31],[26,48],[-18,128]],ne=new Rt(he,W,H.length),de=new Ct;return H.forEach(([ce,se],Se)=>{de.position.set(ce,.012,se),de.updateMatrix(),ne.setMatrixAt(Se,de.matrix)}),ne.instanceMatrix.needsUpdate=!0,e.add(ne),i.add(e),{group:e,curbMat:c,update(ce,se,Se,qe){t.uTime.value=ce,t.uWetness.value=se,t.uRain.value=Se,t.uNeonScale.value=qe}}}function Kr(i){let e=0,t=0;for(let h of i)e+=h.attributes.position.count,t+=h.index?h.index.count:h.attributes.position.count;let n=new Float32Array(e*3),s=new Float32Array(e*3),r=new Float32Array(e*2),a=new Uint32Array(t),o=0,l=0;for(let h of i){let d=h.attributes.position,u=h.attributes.normal,f=h.attributes.uv;if(n.set(d.array,o*3),u&&s.set(u.array,o*3),f&&r.set(f.array,o*2),h.index){let m=h.index.array;for(let _=0;_<m.length;_++)a[l+_]=m[_]+o;l+=m.length}else{for(let m=0;m<d.count;m++)a[l+m]=o+m;l+=d.count}o+=d.count,h.dispose()}let c=new bt;return c.setAttribute("position",new ot(n,3)),c.setAttribute("normal",new ot(s,3)),c.setAttribute("uv",new ot(r,2)),c.setIndex(new ot(a,1)),c.computeBoundingSphere(),c}function Ml(i,e){let t=document.createElement("canvas");return t.width=i,t.height=e,t}function rh(i,e,t,n,s,r){i.save(),i.beginPath(),i.rect(e,t,n,s),i.clip(),i.translate(e,t);let a=(l,c,h,d,u)=>{let f=i.createLinearGradient(l,c,h,d);for(let[m,_]of u)f.addColorStop(m,_);return f},o=(l,c,h,d,u,f=null,m=4)=>{i.font=d,i.textAlign="center",i.textBaseline="middle",f&&(i.strokeStyle=f,i.lineWidth=m,i.strokeText(l,c,h)),i.fillStyle=u,i.fillText(l,c,h)};switch(r){case"COCA_COLA_3D":{i.fillStyle=a(0,0,n,s,[[0,"#c80014"],[.45,"#f20c1f"],[1,"#8c000c"]]),i.fillRect(0,0,n,s),i.strokeStyle="rgba(255,255,255,0.12)",i.lineWidth=2;for(let l=0;l<n;l+=28)i.beginPath(),i.moveTo(l,0),i.lineTo(l,s),i.stroke();for(let l=0;l<s;l+=28)i.beginPath(),i.moveTo(0,l),i.lineTo(n,l),i.stroke();i.fillStyle="rgba(255,255,255,0.92)",i.beginPath(),i.moveTo(0,s*.72),i.bezierCurveTo(n*.28,s*.52,n*.65,s*.92,n,s*.62),i.lineTo(n,s*.72),i.bezierCurveTo(n*.65,s*1,n*.28,s*.62,0,s*.8),i.closePath(),i.fill(),i.fillStyle="rgba(255,235,235,0.45)";for(let l=0;l<36;l++){let c=l*73%100*.01*n,h=l*41%100*.01*s;i.beginPath(),i.arc(c,h,3+l%5*2.2,0,Math.PI*2),i.fill()}o("Coca-Cola",n*.5,s*.36,`italic 900 ${Math.round(s*.36)}px Georgia, "Times New Roman", serif`,"#ffffff","rgba(80,0,0,0.4)",8),o("REAL MAGIC \u2022 NEW YORK",n*.5,s*.88,`700 ${Math.round(s*.095)}px "Helvetica Neue", Arial, sans-serif`,"#ffe8ea");break}case"MARRIOTT_MEGA":{i.fillStyle=a(0,0,n,s,[[0,"#071438"],[.35,"#190b4a"],[.7,"#062c5c"],[1,"#120829"]]),i.fillRect(0,0,n,s);for(let c=0;c<6;c++){i.strokeStyle=["#00e5ff","#ff2d95","#ffbb00","#66ffaa","#3388ff","#ff4466"][c],i.lineWidth=6,i.globalAlpha=.75,i.beginPath();for(let h=0;h<=n;h+=16){let d=s*(.3+c*.09)+Math.sin(h*.012+c*1.1)*s*.14;h===0?i.moveTo(h,d):i.lineTo(h,d)}i.stroke()}i.globalAlpha=1,i.fillStyle="rgba(0, 225, 255, 0.22)",[.42,.65,.52,.84,.58,.75,.45,.68,.9,.55,.62,.48].forEach((c,h)=>{let d=n*.06+h*(n*.075);i.fillRect(d,s*(1-c*.52),n*.048,s*c*.52)}),o("BROADWAY  \u2022  THE HEART OF NEW YORK",n*.5,s*.34,`900 ${Math.round(s*.24)}px "Helvetica Neue", Arial, sans-serif`,"#ffffff","#00d4ff",6),o("MARRIOTT MARQUIS  \u2022  TIMES SQUARE  \u2022  45TH \u2013 46TH ST",n*.5,s*.68,`700 ${Math.round(s*.12)}px "Helvetica Neue", Arial, sans-serif`,"#ffd84d");break}case"LION_KING":{i.fillStyle=a(0,0,0,s,[[0,"#ff8800"],[.45,"#ffbe00"],[.8,"#e84800"],[1,"#260800"]]),i.fillRect(0,0,n,s),i.fillStyle="#fff066",i.beginPath(),i.arc(n*.5,s*.44,s*.34,0,Math.PI*2),i.fill(),i.strokeStyle="#1b0700",i.fillStyle="#1b0700",i.lineWidth=Math.max(4,s*.025);for(let l=0;l<14;l++){let c=l/14*Math.PI*2;i.beginPath(),i.moveTo(n*.5+Math.cos(c)*s*.16,s*.44+Math.sin(c)*s*.16),i.lineTo(n*.5+Math.cos(c)*s*.29,s*.44+Math.sin(c)*s*.29),i.stroke()}i.beginPath(),i.arc(n*.5,s*.44,s*.15,0,Math.PI*2),i.fill(),i.fillStyle="#ffbe00",i.beginPath(),i.arc(n*.46,s*.41,s*.025,0,Math.PI*2),i.arc(n*.54,s*.41,s*.025,0,Math.PI*2),i.fill(),o("DISNEY'S",n*.5,s*.14,`700 ${Math.round(s*.09)}px Georgia, serif`,"#260800"),o("THE LION KING",n*.5,s*.74,`900 ${Math.round(s*.19)}px Georgia, serif`,"#fff6c4","#260800",10),o("MINSKOFF THEATRE \u2022 BROADWAY",n*.5,s*.9,`800 ${Math.round(s*.08)}px "Helvetica Neue", Arial, sans-serif`,"#ffd84d");break}case"WICKED":{i.fillStyle=a(0,0,n,s,[[0,"#011c0c"],[.45,"#076b2c"],[.85,"#19c24b"],[1,"#022610"]]),i.fillRect(0,0,n,s);let l=i.createRadialGradient(n*.5,s*.46,10,n*.5,s*.46,n*.45);l.addColorStop(0,"rgba(130,255,150,0.65)"),l.addColorStop(1,"rgba(0,0,0,0)"),i.fillStyle=l,i.fillRect(0,0,n,s),i.fillStyle="#070a09",i.beginPath(),i.moveTo(n*.5,s*.1),i.lineTo(n*.36,s*.42),i.lineTo(n*.64,s*.42),i.closePath(),i.fill(),i.beginPath(),i.ellipse(n*.5,s*.42,n*.26,s*.05,0,0,Math.PI*2),i.fill(),o("WICKED",n*.5,s*.64,`900 ${Math.round(s*.26)}px Georgia, serif`,"#d8ffe0","#02240d",8),o("BROADWAY\u2019S BIGGEST BLOCKBUSTER",n*.5,s*.87,`700 ${Math.round(s*.08)}px "Helvetica Neue", Arial, sans-serif`,"#9affb2");break}case"HAMILTON":{i.fillStyle=a(0,0,0,s,[[0,"#f2b824"],[.65,"#c88810"],[1,"#291a04"]]),i.fillRect(0,0,n,s),i.fillStyle="#0c0b09",i.beginPath();for(let l=0;l<10;l++){let c=l%2===0?s*.26:s*.11,h=-Math.PI/2+l*Math.PI/5,d=n*.5+Math.cos(h)*c,u=s*.42+Math.sin(h)*c;l===0?i.moveTo(d,u):i.lineTo(d,u)}i.closePath(),i.fill(),o("HAMILTON",n*.5,s*.78,`900 ${Math.round(s*.19)}px Georgia, serif`,"#0c0b09","#ffe280",4),o("AN AMERICAN MUSICAL \u2022 RICHARD RODGERS",n*.5,s*.92,`700 ${Math.round(s*.068)}px "Helvetica Neue", Arial, sans-serif`,"#fff0b3");break}case"MOULIN_ROUGE":{i.fillStyle=a(0,0,n,s,[[0,"#3a0010"],[.5,"#b8002b"],[1,"#2b000a"]]),i.fillRect(0,0,n,s),i.strokeStyle="rgba(255, 200, 90, 0.32)",i.lineWidth=4;for(let l=0;l<20;l++){let c=l/20*Math.PI*2;i.beginPath(),i.moveTo(n*.5,s*.45),i.lineTo(n*.5+Math.cos(c)*n*.65,s*.45+Math.sin(c)*n*.65),i.stroke()}i.strokeStyle="#ff4466",i.lineWidth=10,i.beginPath(),i.moveTo(n*.35,s*.18),i.lineTo(n*.65,s*.52),i.moveTo(n*.65,s*.18),i.lineTo(n*.35,s*.52),i.stroke(),o("MOULIN ROUGE!",n*.5,s*.56,`italic 900 ${Math.round(s*.18)}px Georgia, serif`,"#fff0f5","#6e0019",10),o("THE MUSICAL \u2022 AL HIRSCHFELD THEATRE",n*.5,s*.82,`800 ${Math.round(s*.075)}px "Helvetica Neue", Arial, sans-serif`,"#ffd666");break}case"ALADDIN":{i.fillStyle=a(0,0,0,s,[[0,"#0a0f42"],[.55,"#2b1b78"],[1,"#120836"]]),i.fillRect(0,0,n,s),i.strokeStyle="#ffd040",i.lineWidth=8,i.beginPath(),i.arc(n*.5,s*.42,s*.28,.2,Math.PI*1.85),i.stroke(),o("DISNEY'S",n*.5,s*.17,`700 ${Math.round(s*.09)}px Georgia, serif`,"#7ae2ff"),o("ALADDIN",n*.5,s*.48,`900 ${Math.round(s*.24)}px Georgia, serif`,"#ffd84d","#4a1b8c",8),o("NEW AMSTERDAM THEATRE \u2022 42ND ST",n*.5,s*.82,`700 ${Math.round(s*.075)}px "Helvetica Neue", Arial, sans-serif`,"#a8e8ff");break}case"CHICAGO":{i.fillStyle="#09090d",i.fillRect(0,0,n,s),i.fillStyle="#d40022",i.fillRect(0,s*.22,n,s*.46),o("CHICAGO",n*.5,s*.46,`900 ${Math.round(s*.28)}px Impact, "Arial Black", sans-serif`,"#ffffff","#09090d",10),o("THE MUSICAL \u2022 AMBASSADOR THEATRE",n*.5,s*.83,`800 ${Math.round(s*.08)}px "Helvetica Neue", Arial, sans-serif`,"#ff4055");break}case"NASDAQ":{i.fillStyle=a(0,0,n,s,[[0,"#002255"],[.4,"#0072c6"],[.75,"#00b4e6"],[1,"#001e4a"]]),i.fillRect(0,0,n,s),i.strokeStyle="rgba(130, 235, 255, 0.24)",i.lineWidth=2;for(let c=0;c<n;c+=48)i.beginPath(),i.moveTo(c,0),i.lineTo(c,s),i.stroke();for(let c=0;c<s;c+=36)i.beginPath(),i.moveTo(0,c),i.lineTo(n,c),i.stroke();i.strokeStyle="#66ffcc",i.lineWidth=7,i.beginPath();let l=[.78,.72,.74,.62,.65,.52,.56,.4,.44,.32,.24];l.forEach((c,h)=>{let d=h/(l.length-1)*n,u=c*s;h===0?i.moveTo(d,u):i.lineTo(d,u)}),i.stroke(),o("Nasdaq",n*.5,s*.34,`900 ${Math.round(s*.25)}px "Helvetica Neue", Arial, sans-serif`,"#ffffff","#003875",6),o("MARKETSITE \u2022 TIMES SQUARE",n*.5,s*.58,`800 ${Math.round(s*.09)}px "Helvetica Neue", Arial, sans-serif`,"#99eeff"),i.fillStyle="rgba(0, 12, 34, 0.85)",i.fillRect(0,s*.74,n,s*.22),o("NDX 21,842 \u25B21.4%   AAPL \u25B22.1%   NVDA \u25B23.8%   MSFT \u25B21.2%",n*.5,s*.85,`700 ${Math.round(s*.075)}px Menlo, monospace`,"#55ffaa");break}case"REUTERS":{i.fillStyle=a(0,0,0,s,[[0,"#12141a"],[.55,"#1d222e"],[1,"#0c0d12"]]),i.fillRect(0,0,n,s);let l=n*.5,c=s*.28,h=Math.min(n,s)*.16;for(let d=0;d<3;d++){let u=10+d*4;for(let f=0;f<u;f++){let m=f/u*Math.PI*2+d*.2,_=h*(.45+d*.28);i.fillStyle=d===2?"#ff8000":"#ffaa33",i.beginPath(),i.arc(l+Math.cos(m)*_,c+Math.sin(m)*_,4+d*1.5,0,Math.PI*2),i.fill()}}o("THOMSON",n*.5,s*.56,`700 ${Math.round(s*.11)}px "Helvetica Neue", Arial, sans-serif`,"#ffffff"),o("REUTERS",n*.5,s*.7,`900 ${Math.round(s*.14)}px "Helvetica Neue", Arial, sans-serif`,"#ff8811"),i.fillStyle="#ff8000",i.fillRect(n*.08,s*.82,n*.84,s*.09),o("LIVE GLOBAL MARKETS \u2022 3 TIMES SQUARE",n*.5,s*.865,`800 ${Math.round(s*.055)}px "Helvetica Neue", Arial, sans-serif`,"#0a0b0e");break}case"ONE_TS_TOP":{i.fillStyle=a(0,0,n,s,[[0,"#070a24"],[.5,"#1e104d"],[1,"#09071a"]]),i.fillRect(0,0,n,s);let l=i.createRadialGradient(n*.5,s*.42,8,n*.5,s*.42,n*.5);l.addColorStop(0,"rgba(255,220,100,0.75)"),l.addColorStop(.5,"rgba(255,60,140,0.35)"),l.addColorStop(1,"rgba(0,0,0,0)"),i.fillStyle=l,i.fillRect(0,0,n,s),o("ONE TIMES",n*.5,s*.34,`900 ${Math.round(s*.18)}px "Helvetica Neue", Arial, sans-serif`,"#ffffff","#ff2266",6),o("SQUARE",n*.5,s*.56,`900 ${Math.round(s*.21)}px "Helvetica Neue", Arial, sans-serif`,"#ffd952","#4a0830",6),o("CROSSROADS OF THE WORLD",n*.5,s*.82,`800 ${Math.round(s*.08)}px "Helvetica Neue", Arial, sans-serif`,"#88f0ff");break}case"ONE_TS_RED":{i.fillStyle=a(0,0,n,s,[[0,"#ff004c"],[.55,"#b80066"],[1,"#3d0044"]]),i.fillRect(0,0,n,s),i.strokeStyle="rgba(255,255,255,0.28)",i.lineWidth=8,i.strokeRect(20,20,n-40,s-40),o("NYC",n*.5,s*.38,`900 ${Math.round(s*.34)}px "Helvetica Neue", Arial, sans-serif`,"#ffffff"),o("NEW YORK CITY \u2022 LIVE",n*.5,s*.76,`800 ${Math.round(s*.1)}px "Helvetica Neue", Arial, sans-serif`,"#ffe066");break}case"ONE_TS_TECH":{i.fillStyle=a(0,0,n,s,[[0,"#001638"],[.5,"#0062e6"],[1,"#00c6ff"]]),i.fillRect(0,0,n,s),i.strokeStyle="rgba(255,255,255,0.45)",i.lineWidth=5,i.beginPath(),i.ellipse(n*.5,s*.5,n*.4,s*.28,-.25,0,Math.PI*2),i.stroke(),i.beginPath(),i.ellipse(n*.5,s*.5,n*.36,s*.24,.35,0,Math.PI*2),i.stroke(),o("SAMSUNG",n*.5,s*.44,`900 ${Math.round(s*.2)}px "Helvetica Neue", Arial, sans-serif`,"#ffffff"),o("GALAXY \u2022 TIMES SQUARE",n*.5,s*.72,`700 ${Math.round(s*.095)}px "Helvetica Neue", Arial, sans-serif`,"#ccf2ff");break}case"I_LOVE_NY":{i.fillStyle="#d4dae4",i.fillRect(0,0,n,s),i.strokeStyle="#0e1016",i.lineWidth=18,i.strokeRect(14,14,n-28,s-28),i.fillStyle="#e00024";let l=n*.64,c=s*.34,h=s*.13;i.beginPath(),i.moveTo(l,c+h*.95),i.bezierCurveTo(l-h*1.35,c+h*.1,l-h*1.1,c-h*1.05,l,c-h*.25),i.bezierCurveTo(l+h*1.1,c-h*1.05,l+h*1.35,c+h*.1,l,c+h*.95),i.fill(),o("I",n*.33,s*.36,`900 ${Math.round(s*.36)}px Georgia, serif`,"#0e1016"),o("NY",n*.5,s*.74,`900 ${Math.round(s*.38)}px Georgia, serif`,"#0e1016");break}case"DISNEY_STORE":{i.fillStyle=a(0,0,0,s,[[0,"#04124a"],[.6,"#1438a8"],[1,"#2666e0"]]),i.fillRect(0,0,n,s),i.strokeStyle="#ffeb80",i.lineWidth=5,i.beginPath(),i.arc(n*.5,s*.56,s*.38,Math.PI*1.1,Math.PI*1.9),i.stroke(),i.fillStyle="#8ec8ff";let l=n*.5;i.fillRect(l-45,s*.45,90,s*.42),i.beginPath(),i.moveTo(l,s*.12),i.lineTo(l-24,s*.45),i.lineTo(l+24,s*.45),i.closePath(),i.fill(),o("Disney",n*.5,s*.54,`italic 900 ${Math.round(s*.28)}px Georgia, serif`,"#ffffff","#051654",8),o("TIMES SQUARE \u2022 1540 BROADWAY",n*.5,s*.86,`800 ${Math.round(s*.08)}px "Helvetica Neue", Arial, sans-serif`,"#ffe57f");break}case"GREAT_WALL_1540":{i.fillStyle=a(0,0,n,s,[[0,"#140529"],[.4,"#400b6e"],[.75,"#c41268"],[1,"#ff6a00"]]),i.fillRect(0,0,n,s),i.strokeStyle="rgba(0, 245, 255, 0.72)",i.lineWidth=4;for(let l=1;l<=5;l++){let c=l*.16;i.strokeRect(n*(.5-c*.5),s*(.5-c*.5),n*c,s*c)}o("1540 BROADWAY",n*.5,s*.36,`900 ${Math.round(s*.19)}px "Helvetica Neue", Arial, sans-serif`,"#ffffff","#ff0077",6),o("NEW YORK \u2022 FASHION \u2022 CULTURE",n*.5,s*.68,`800 ${Math.round(s*.1)}px "Helvetica Neue", Arial, sans-serif`,"#00f0ff");break}case"TSX_STAGE":{i.fillStyle=a(0,0,n,s,[[0,"#0c0524"],[.35,"#2b066b"],[.7,"#d90479"],[1,"#00c8ff"]]),i.fillRect(0,0,n,s);for(let l=0;l<24;l++){let c=(.18+Math.abs(Math.sin(l*.65))*.55)*s;i.fillStyle=l%2===0?"rgba(0,235,255,0.42)":"rgba(255,50,165,0.45)",i.fillRect(l/24*n+4,s-c,n/24-8,c)}o("TSX BROADWAY",n*.5,s*.36,`900 ${Math.round(s*.22)}px "Helvetica Neue", Arial, sans-serif`,"#ffffff","#ff0088",7),o("LIVE STAGE \u2022 PALACE THEATRE \u2022 47TH ST",n*.5,s*.68,`800 ${Math.round(s*.095)}px "Helvetica Neue", Arial, sans-serif`,"#88f8ff");break}case"HERSHEYS_20TS":{i.fillStyle=a(0,0,n,s,[[0,"#2a0e05"],[.5,"#59200b"],[1,"#361206"]]),i.fillRect(0,0,n,s),i.fillStyle=a(0,s*.14,0,s*.22,[[0,"#c0c8d4"],[.5,"#ffffff"],[1,"#8c94a0"]]),i.fillRect(0,s*.14,n,s*.07),i.fillRect(0,s*.79,n,s*.07),o("HERSHEY'S",n*.5,s*.44,`900 ${Math.round(s*.24)}px "Helvetica Neue", Arial, sans-serif`,"#ffffff","#1a0802",8),o("CHOCOLATE WORLD \u2022 7TH AVE & 47TH",n*.5,s*.67,`800 ${Math.round(s*.088)}px "Helvetica Neue", Arial, sans-serif`,"#ffcb66");break}case"MMS_WORLD":{i.fillStyle="#ffcf00",i.fillRect(0,0,n,s),["#e6001c","#0072e5","#00a846","#ff6d00","#6d2e1b"].forEach((c,h)=>{i.fillStyle=c,i.beginPath(),i.arc(n*(.14+h*.18),s*.78,s*.13,0,Math.PI*2),i.fill(),o("m",n*(.14+h*.18),s*.78,`900 ${Math.round(s*.12)}px Georgia, serif`,"#ffffff")}),o("M&M'S",n*.5,s*.34,`900 ${Math.round(s*.32)}px "Arial Black", sans-serif`,"#4a1d08","#ffffff",10),o("NEW YORK \u2022 1600 BROADWAY",n*.5,s*.58,`900 ${Math.round(s*.09)}px "Helvetica Neue", Arial, sans-serif`,"#4a1d08");break}case"ABC_STUDIOS":{i.fillStyle=a(0,0,n,s,[[0,"#071430"],[.45,"#0b3578"],[.8,"#0077dd"],[1,"#071430"]]),i.fillRect(0,0,n,s),i.fillStyle="#ffbb00",i.fillRect(0,0,n,s*.12),i.fillRect(0,s*.88,n,s*.12),o("\u25CF  LIVE FROM TIMES SQUARE STUDIOS  \u2022  GOOD MORNING AMERICA  \u2022  ABC NEWS  \u2022  1500 BROADWAY  \u25CF",n*.5,s*.5,`900 ${Math.round(s*.3)}px "Helvetica Neue", Arial, sans-serif`,"#ffffff");break}case"HARD_ROCK":{i.fillStyle=a(0,0,0,s,[[0,"#2a0505"],[.5,"#8a1210"],[1,"#1a0404"]]),i.fillRect(0,0,n,s),i.fillStyle="#f7be20",i.beginPath(),i.arc(n*.5,s*.48,s*.36,0,Math.PI*2),i.fill(),i.strokeStyle="#8a1210",i.lineWidth=10,i.stroke(),o("Hard Rock",n*.5,s*.42,`900 ${Math.round(s*.21)}px Georgia, serif`,"#8a1210","#fff4cc",4),o("CAFE \u2022 NEW YORK",n*.5,s*.66,`900 ${Math.round(s*.11)}px "Helvetica Neue", Arial, sans-serif`,"#1a0404");break}case"PRUDENTIAL":{i.fillStyle=a(0,0,n,s,[[0,"#00306b"],[.5,"#0062b8"],[1,"#002857"]]),i.fillRect(0,0,n,s),i.fillStyle="rgba(255,255,255,0.16)",i.beginPath(),i.arc(n*.5,s*.42,s*.32,0,Math.PI*2),i.fill(),o("Prudential",n*.5,s*.48,`800 ${Math.round(s*.26)}px Georgia, serif`,"#ffffff"),o("TWO TIMES SQUARE \u2022 NYC",n*.5,s*.8,`700 ${Math.round(s*.09)}px "Helvetica Neue", Arial, sans-serif`,"#99ddff");break}case"MCDONALDS":{i.fillStyle="#c80815",i.fillRect(0,0,n,s),i.strokeStyle="#ffcb05",i.lineWidth=Math.max(12,s*.085),i.beginPath(),i.moveTo(n*.28,s*.72),i.quadraticCurveTo(n*.38,s*.08,n*.5,s*.55),i.quadraticCurveTo(n*.62,s*.08,n*.72,s*.72),i.stroke(),o("TIMES SQUARE FLAGSHIP",n*.5,s*.88,`800 ${Math.round(s*.09)}px "Helvetica Neue", Arial, sans-serif`,"#ffeb75");break}case"SONY_MUSIC":{i.fillStyle=a(0,0,n,s,[[0,"#07041a"],[.5,"#2b095e"],[1,"#004b82"]]),i.fillRect(0,0,n,s),i.strokeStyle="#00f2ff",i.lineWidth=6;for(let l=0;l<4;l++)i.beginPath(),i.arc(n*.5,s*.5,(.14+l*.11)*s,0,Math.PI*2),i.stroke();o("SONY",n*.5,s*.42,`900 ${Math.round(s*.28)}px Georgia, serif`,"#ffffff","#00d4ff",5),o("MUSIC \u2022 CINEMA \u2022 NEW YORK",n*.5,s*.76,`700 ${Math.round(s*.095)}px "Helvetica Neue", Arial, sans-serif`,"#99f6ff");break}case"HADESTOWN":{i.fillStyle=a(0,0,0,s,[[0,"#120806"],[.55,"#40140a"],[1,"#0b0605"]]),i.fillRect(0,0,n,s),i.fillStyle="#e6192e",i.beginPath(),i.arc(n*.5,s*.34,s*.18,0,Math.PI*2),i.fill(),o("HADESTOWN",n*.5,s*.66,`900 ${Math.round(s*.18)}px Georgia, serif`,"#ffcf66"),o("WALTER KERR THEATRE \u2022 48TH ST",n*.5,s*.86,`700 ${Math.round(s*.075)}px "Helvetica Neue", Arial, sans-serif`,"#ff7766");break}case"BOOK_OF_MORMON":{i.fillStyle="#f5f2e8",i.fillRect(0,0,n,s),i.fillStyle="#111111",i.fillRect(n*.06,s*.08,n*.88,s*.84),i.strokeStyle="#ffd23f",i.lineWidth=8,i.strokeRect(n*.09,s*.12,n*.82,s*.76),o("THE BOOK OF",n*.5,s*.34,`800 ${Math.round(s*.13)}px Georgia, serif`,"#ffd23f"),o("MORMON",n*.5,s*.56,`900 ${Math.round(s*.22)}px Georgia, serif`,"#ffffff"),o("EUGENE O\u2019NEILL THEATRE \u2022 49TH ST",n*.5,s*.79,`700 ${Math.round(s*.07)}px "Helvetica Neue", Arial, sans-serif`,"#ffd23f");break}case"GATSBY":{i.fillStyle="#071210",i.fillRect(0,0,n,s),i.strokeStyle="#f0c44d",i.lineWidth=6;for(let l=0;l<6;l++)i.beginPath(),i.moveTo(n*.5,s*.95),i.lineTo(n*(.05+l*.18),s*.05),i.stroke();i.fillStyle="rgba(7,18,16,0.75)",i.fillRect(n*.08,s*.26,n*.84,s*.48),i.strokeRect(n*.08,s*.26,n*.84,s*.48),o("THE GREAT",n*.5,s*.4,`700 ${Math.round(s*.13)}px Georgia, serif`,"#f5d472"),o("GATSBY",n*.5,s*.6,`900 ${Math.round(s*.22)}px Georgia, serif`,"#ffffff"),o("BROADWAY THEATRE",n*.5,s*.86,`700 ${Math.round(s*.075)}px "Helvetica Neue", Arial, sans-serif`,"#52ffb8");break}case"ZIPPER_NEWS":{i.fillStyle="#0a0406",i.fillRect(0,0,n,s),i.fillStyle="#ff2222",i.fillRect(0,0,n,s*.14),i.fillRect(0,s*.86,n,s*.14),o("\u2605 BREAKING: TIMES SQUARE LIVE \u2022 MIDTOWN MANHATTAN \u2022 BROADWAY SHOWS TONIGHT \u2022 NEW YORK CITY \u2605",n*.5,s*.5,`900 ${Math.round(s*.42)}px Menlo, "Courier New", monospace`,"#ffcf33");break}case"LUXURY_WATCH":{i.fillStyle=a(0,0,n,s,[[0,"#021a12"],[.5,"#07452e"],[1,"#02120c"]]),i.fillRect(0,0,n,s),i.strokeStyle="#ffd566",i.lineWidth=8,i.beginPath(),i.arc(n*.5,s*.42,s*.25,0,Math.PI*2),i.stroke(),i.beginPath(),i.moveTo(n*.5,s*.42),i.lineTo(n*.5,s*.24),i.moveTo(n*.5,s*.42),i.lineTo(n*.61,s*.48),i.stroke(),o("GEN\xC8VE \u2022 NEW YORK",n*.5,s*.78,`800 ${Math.round(s*.11)}px Georgia, serif`,"#ffe082");break}case"MORGAN_STANLEY":{i.fillStyle="#061a38",i.fillRect(0,0,n,s),i.fillStyle="#00a8e8",i.fillRect(0,s*.72,n,s*.1),o("Morgan Stanley",n*.5,s*.4,`800 ${Math.round(s*.24)}px Georgia, serif`,"#ffffff"),o("1585 BROADWAY \u2022 NEW YORK  \u2022  S&P 500 \u25B20.9%  \u2022  DOW \u25B20.7%",n*.5,s*.88,`700 ${Math.round(s*.095)}px Menlo, monospace`,"#7ee8ff");break}case"BUBBA_GUMP":{i.fillStyle="#113a7a",i.fillRect(0,0,n,s),i.fillStyle="#d91e2a",i.fillRect(n*.06,s*.14,n*.88,s*.56),o("BUBBA GUMP",n*.5,s*.42,`900 ${Math.round(s*.22)}px Impact, sans-serif`,"#ffffff","#0b224a",6),o("SHRIMP CO. \u2022 44TH & BROADWAY",n*.5,s*.84,`800 ${Math.round(s*.095)}px "Helvetica Neue", Arial, sans-serif`,"#ffdd55");break}case"SPORTS_LIVE":{i.fillStyle=a(0,0,n,s,[[0,"#002a80"],[.55,"#0052cc"],[1,"#ff5900"]]),i.fillRect(0,0,n,s),o("NEW YORK LIVE",n*.5,s*.36,`900 ${Math.round(s*.22)}px Impact, sans-serif`,"#ffffff","#001540",6),o("GARDEN \u2022 BROADWAY \u2022 TONIGHT 8PM",n*.5,s*.72,`800 ${Math.round(s*.11)}px "Helvetica Neue", Arial, sans-serif`,"#ffbb33");break}case"MARQUIS_THEATRE":{i.fillStyle="#190814",i.fillRect(0,0,n,s),i.strokeStyle="#ffcf40",i.lineWidth=10,i.strokeRect(10,10,n-20,s-20),o("MARQUIS THEATRE",n*.5,s*.38,`900 ${Math.round(s*.25)}px Georgia, serif`,"#ffe899"),o("BROADWAY\u2019S GRAND STAGE \u2022 1535 BROADWAY",n*.5,s*.74,`700 ${Math.round(s*.11)}px "Helvetica Neue", Arial, sans-serif`,"#ff66aa");break}case"PALACE_THEATRE":{i.fillStyle="#24050c",i.fillRect(0,0,n,s),i.strokeStyle="#ffd566",i.lineWidth=10,i.strokeRect(12,12,n-24,s-24),o("THE PALACE",n*.5,s*.4,`900 ${Math.round(s*.28)}px Georgia, serif`,"#fff2bd"),o("HISTORIC BROADWAY THEATRE \u2022 EST. 1913",n*.5,s*.76,`700 ${Math.round(s*.1)}px "Helvetica Neue", Arial, sans-serif`,"#ff88a8");break}case"VIACOM_PARAMOUNT":{i.fillStyle=a(0,0,0,s,[[0,"#002266"],[.55,"#0055cc"],[1,"#0099ff"]]),i.fillRect(0,0,n,s),i.fillStyle="#d8eeff",i.beginPath(),i.moveTo(n*.25,s*.82),i.lineTo(n*.5,s*.22),i.lineTo(n*.75,s*.82),i.closePath(),i.fill(),o("Paramount",n*.5,s*.58,`italic 900 ${Math.round(s*.24)}px Georgia, serif`,"#ffffff","#002266",8),o("1515 BROADWAY \u2022 ONE ASTOR PLAZA",n*.5,s*.86,`700 ${Math.round(s*.08)}px "Helvetica Neue", Arial, sans-serif`,"#b8e8ff");break}default:i.fillStyle="#111828",i.fillRect(0,0,n,s),o("TIMES SQUARE NYC",n*.5,s*.5,`900 ${Math.round(s*.2)}px Arial, sans-serif`,"#ffffff")}i.restore()}function T0(i){let e=new Mt;e.name="TimesSquareBillboards";let t=2048,n=2048,s=4,r=6,a=t/s,o=n/r,l=["COCA_COLA_3D","MARRIOTT_MEGA","LION_KING","WICKED","HAMILTON","MOULIN_ROUGE","ALADDIN","CHICAGO","NASDAQ","REUTERS","ONE_TS_TOP","ONE_TS_RED","ONE_TS_TECH","I_LOVE_NY","DISNEY_STORE","GREAT_WALL_1540","TSX_STAGE","HERSHEYS_20TS","MMS_WORLD","ABC_STUDIOS","HARD_ROCK","PRUDENTIAL","MCDONALDS","SONY_MUSIC"],c={};l.forEach((ge,ze)=>{c[ge]=ze});let h=Ml(t,n),d=h.getContext("2d");d.fillStyle="#05060a",d.fillRect(0,0,t,n),l.forEach((ge,ze)=>{let Xe=ze%s,Qe=Math.floor(ze/s);rh(d,Xe*a,Qe*o,a,o,ge)});let u=new Lt(h);u.colorSpace=yt,u.anisotropy=8,u.minFilter=ai,u.magFilter=Qt;let f=["HADESTOWN","BOOK_OF_MORMON","GATSBY","ZIPPER_NEWS","LUXURY_WATCH","MORGAN_STANLEY","BUBBA_GUMP","SPORTS_LIVE"],m={};f.forEach((ge,ze)=>{m[ge]=ze});let _=Ml(1024,1024),p=_.getContext("2d");f.forEach((ge,ze)=>{let Xe=ze%2,Qe=Math.floor(ze/2);rh(p,Xe*512,Qe*256,512,256,ge)});let g=new Lt(_);g.colorSpace=yt,g.anisotropy=8;let y=["MARQUIS_THEATRE","PALACE_THEATRE","VIACOM_PARAMOUNT","ABC_STUDIOS"],S={};y.forEach((ge,ze)=>{S[ge]=ze});let v=Ml(1024,512),w=v.getContext("2d");y.forEach((ge,ze)=>{rh(w,ze%2*512,Math.floor(ze/2)*256,512,256,ge)});let T=new Lt(v);T.colorSpace=yt,T.anisotropy=8;let x={uTime:{value:0},uBoost:{value:1.12}};function E(ge){return new Bt({uniforms:{uMap:{value:ge},uTime:x.uTime,uBoost:x.uBoost},vertexShader:`
        attribute vec4 aBounds;
        attribute vec3 aParams; // (animMode, phase, localBoost)
        varying vec2 vUv;
        varying vec3 vWorldPos;
        varying vec4 vBounds;
        varying vec3 vParams;
        void main() {
          vUv = uv;
          vBounds = aBounds;
          vParams = aParams;
          vec4 wp = modelMatrix * vec4(position, 1.0);
          vWorldPos = wp.xyz;
          gl_Position = projectionMatrix * viewMatrix * wp;
        }
      `,fragmentShader:`
        uniform sampler2D uMap;
        uniform float uTime;
        uniform float uBoost;
        varying vec2 vUv;
        varying vec3 vWorldPos;
        varying vec4 vBounds;
        varying vec3 vParams;

        void main() {
          float animMode = vParams.x;
          float phase = vParams.y;
          float localBoost = vParams.z;
          vec2 localUv = vUv;
          float extraGlow = 1.0;

          if (animMode > 0.5 && animMode < 1.5) {
            localUv.x = fract(localUv.x + uTime * 0.12 + phase);
          } else if (animMode > 1.5 && animMode < 2.5) {
            float wave = sin(localUv.x * 18.0 - uTime * 2.6 + localUv.y * 5.0 + phase);
            localUv.y = clamp(localUv.y + wave * 0.012, 0.01, 0.99);
            extraGlow = 0.92 + 0.24 * (0.5 + 0.5 * wave);
          } else {
            float sweep = sin((localUv.x * 2.2 - localUv.y * 0.9) * 3.14 - uTime * 1.15 + phase);
            extraGlow = 0.94 + 0.14 * pow(max(0.0, sweep), 4.0);
          }

          vec2 atlasUv = vBounds.xy + localUv * vBounds.zw;
          vec3 col = texture2D(uMap, atlasUv).rgb;

          if (animMode > 2.5) {
            float borderX = min(vUv.x, 1.0 - vUv.x);
            float borderY = min(vUv.y, 1.0 - vUv.y);
            float inBorder = step(min(borderX, borderY), 0.055);
            if (inBorder > 0.5) {
              float perim = (vUv.x * 28.0 + vUv.y * 12.0);
              float bulb = pow(0.5 + 0.5 * sin(perim * 6.283 - uTime * 9.0 + phase), 4.0);
              col = mix(col, vec3(1.5, 1.15, 0.45) * (0.45 + 1.1 * bulb), 0.85);
            }
          }

          float camDist = length(cameraPosition - vWorldPos);
          float closeFade = 1.0 - smoothstep(10.0, 42.0, camDist);
          if (closeFade > 0.01) {
            vec2 px = fract(vUv * vec2(140.0, 90.0));
            float dotMask = smoothstep(0.08, 0.26, px.x) * smoothstep(0.08, 0.26, px.y)
                          * smoothstep(0.08, 0.26, 1.0 - px.x) * smoothstep(0.08, 0.26, 1.0 - px.y);
            col *= mix(1.0, 0.72 + 0.34 * dotMask, closeFade);
          }

          float edge = smoothstep(0.0, 0.014, vUv.x) * smoothstep(0.0, 0.014, 1.0 - vUv.x)
                     * smoothstep(0.0, 0.018, vUv.y) * smoothstep(0.0, 0.018, 1.0 - vUv.y);
          col *= mix(0.15, 1.0, edge);

          vec3 finalCol = col * uBoost * localBoost * extraGlow;
          gl_FragColor = vec4(finalCol, 1.0);
        }
      `})}let I=new Le({color:1119e3,roughness:.65,metalness:.75}),R=[],L={1:[],2:[],3:[]},D=new At,U=new vn,B=new O,V=new O(1,1,1),J=new O(0,1,0);function G(ge,ze,Xe,Qe,Ze,ht,pt,vt){let gt=ge.index?ge.toNonIndexed():ge,lt=gt.attributes.position.count,C=Ze%Xe,De=Math.floor(Ze/Xe),Te=C/Xe+.002,we=(C+1)/Xe-.002,le=1-De/Qe-.002,at=1-(De+1)/Qe+.002,Ue=new Float32Array(lt*4),He=new Float32Array(lt*3);for(let A=0;A<lt;A++)Ue[A*4]=Te,Ue[A*4+1]=at,Ue[A*4+2]=we-Te,Ue[A*4+3]=le-at,He[A*3]=ht,He[A*3+1]=pt,He[A*3+2]=vt;gt.setAttribute("aBounds",new ot(Ue,4)),gt.setAttribute("aParams",new ot(He,3)),L[ze].push(gt)}function z(ge){let{x0:ze,z0:Xe,x1:Qe,z1:Ze,nx:ht,nz:pt,y0:vt,y1:gt,ad:lt,atlas:C=1,anim:De=0,phase:Te=0,offset:we=.55,depth:le=.45,boost:at=1}=ge,Ue=Qe-ze,He=Ze-Xe,A=Math.hypot(Ue,He),M=gt-vt;if(A<.5||M<.5)return;let X=(ze+Qe)*.5+ht*we,ue=(Xe+Ze)*.5+pt*we,ae=(vt+gt)*.5,oe=Math.atan2(ht,pt),ve,ee,te;C===1?(ve=4,ee=6,te=c[lt]??0):C===2?(ve=2,ee=4,te=m[lt]??0):(ve=2,ee=2,te=S[lt]??0),U.setFromAxisAngle(J,oe);let Me=new Ge(A+.35,M+.35,le).toNonIndexed();B.set(X-ht*(le*.52),ae,ue-pt*(le*.52)),D.compose(B,U,V),Me.applyMatrix4(D),R.push(Me);let Oe=new Pt(A,M).toNonIndexed();B.set(X,ae,ue),D.compose(B,U,V),Oe.applyMatrix4(D),G(Oe,C,ve,ee,te,De,Te,at)}function q(ge){let{cx:ze,cz:Xe,radius:Qe,y0:Ze,y1:ht,thetaStart:pt,thetaLength:vt,ad:gt,atlas:lt=1,anim:C=0,phase:De=0,boost:Te=1,segs:we=24}=ge,le=ht-Ze,at,Ue,He;lt===1?(at=4,Ue=6,He=c[gt]??0):lt===2?(at=2,Ue=4,He=m[gt]??0):(at=2,Ue=2,He=S[gt]??0);let A=new Ke(Qe,Qe,le,we,1,!0,pt,vt).toNonIndexed();A.translate(ze,(Ze+ht)*.5,Xe),G(A,lt,at,Ue,He,C,De,Te);let M=new Ke(Qe-.35,Qe-.35,le+.4,we,1,!1,pt,vt).toNonIndexed();M.translate(ze,(Ze+ht)*.5,Xe),R.push(M)}let Q=Ml(512,512),k=Q.getContext("2d"),he=new Lt(Q);he.colorSpace=yt;let W=new je({map:he}),H=13.8,ne=19,de=new be(new Pt(H,ne),W);de.position.set(21.65,55.5,155.45),de.rotation.y=Math.PI,e.add(de);let ce=new be(new Ge(H+.5,ne+.5,.8),I);ce.position.set(21.65,55.5,155.92),e.add(ce),z({x0:27.6,z0:155.8,x1:15.7,z1:155.8,nx:0,nz:-1,y0:84,y1:108,ad:"ONE_TS_TOP",anim:0,phase:.2,offset:.4,boost:1.05}),z({x0:28.4,z0:155.8,x1:14.9,z1:155.8,nx:0,nz:-1,y0:66.5,y1:82.5,ad:"ONE_TS_TECH",anim:2,phase:1.1,offset:.4,boost:1.02}),z({x0:28.4,z0:155.8,x1:14.9,z1:155.8,nx:0,nz:-1,y0:28,y1:44.5,ad:"ONE_TS_RED",anim:0,phase:2.3,offset:.4,boost:1.02}),z({x0:28,z0:155.8,x1:15.3,z1:155.8,nx:0,nz:-1,y0:13.5,y1:26.8,ad:"I_LOVE_NY",anim:0,phase:.7,offset:.4,boost:.74}),z({x0:26.8,z0:155.9,x1:16.5,z1:155.9,nx:0,nz:-1,y0:8.6,y1:12.2,ad:"ZIPPER_NEWS",atlas:2,anim:1,phase:0,offset:.45,boost:1.08}),z({x0:17.5,z0:196,x1:18.2,z1:156.5,nx:-1,nz:0,y0:8.6,y1:12.2,ad:"ZIPPER_NEWS",atlas:2,anim:1,phase:.3,offset:.65,boost:1.05}),z({x0:17.5,z0:193,x1:18.2,z1:159,nx:-1,nz:0,y0:18,y1:52,ad:"SONY_MUSIC",anim:0,phase:1.7,offset:.65,boost:1}),z({x0:17.5,z0:190,x1:18.2,z1:161,nx:-1,nz:0,y0:55,y1:86,ad:"SPORTS_LIVE",atlas:2,anim:0,phase:2.9,offset:.65,boost:.98}),z({x0:25.3,z0:158,x1:35.4,z1:195,nx:.97,nz:-.25,y0:18,y1:54,ad:"MOULIN_ROUGE",anim:0,phase:.5,offset:.65,boost:1.02}),z({x0:26,z0:161,x1:34.8,z1:192,nx:.97,nz:-.25,y0:57,y1:88,ad:"LUXURY_WATCH",atlas:2,anim:0,phase:1.4,offset:.65,boost:.98}),z({x0:-28,z0:-198.7,x1:-12.6,z1:-198.7,nx:0,nz:1,y0:28,y1:45.5,ad:"COCA_COLA_3D",anim:2,phase:0,offset:.6,boost:.96}),z({x0:-26.5,z0:-206,x1:-13.5,z1:-206,nx:0,nz:1,y0:50,y1:72,ad:"PRUDENTIAL",anim:0,phase:1.2,offset:.6,boost:1}),z({x0:-27.2,z0:-198.8,x1:-13.4,z1:-198.8,nx:0,nz:1,y0:16.5,y1:27,ad:"ONE_TS_TECH",anim:0,phase:2.1,offset:.55,boost:.98}),z({x0:-26.5,z0:-198.8,x1:-14.2,z1:-198.8,nx:0,nz:1,y0:6.2,y1:15.5,ad:"I_LOVE_NY",anim:0,phase:.4,offset:.55,boost:.72}),z({x0:-11,z0:-214,x1:-13.5,z1:-200,nx:1,nz:0,y0:14,y1:42,ad:"WICKED",anim:0,phase:1.9,offset:.6,boost:1}),z({x0:-18.5,z0:-42.5,x1:-27.5,z1:-99.5,nx:.987,nz:-.156,y0:9.5,y1:34.5,ad:"MARRIOTT_MEGA",anim:2,phase:.5,offset:.85,boost:1.02}),z({x0:-19.5,z0:-48,x1:-26.5,z1:-94,nx:.987,nz:-.156,y0:36,y1:46,ad:"MARQUIS_THEATRE",atlas:3,anim:3,phase:.8,offset:.85,boost:.95}),z({x0:-48,z0:-40.2,x1:-22,z1:-41.5,nx:0,nz:1,y0:10,y1:28,ad:"HAMILTON",anim:0,phase:2.2,offset:1.1,boost:.96}),z({x0:17.3,z0:-93.5,x1:18,z1:-40.5,nx:-1,nz:.01,y0:14.5,y1:38,ad:"GREAT_WALL_1540",anim:2,phase:1.3,offset:.95,boost:1.02}),z({x0:17.4,z0:-91,x1:17.9,z1:-64,nx:-1,nz:.01,y0:5.8,y1:13.6,ad:"DISNEY_STORE",anim:0,phase:.1,offset:.85,boost:1}),z({x0:17.6,z0:-62.5,x1:18,z1:-41.5,nx:-1,nz:.01,y0:5.8,y1:13.6,ad:"GATSBY",atlas:2,anim:3,phase:1.5,offset:.85,boost:.96}),z({x0:17.5,z0:-84,x1:17.8,z1:-50,nx:-1,nz:.01,y0:40,y1:62,ad:"SPORTS_LIVE",atlas:2,anim:0,phase:2.7,offset:.9,boost:.98}),q({cx:55.2,cz:143.6,radius:8.2,y0:7.5,y1:42.5,thetaStart:Math.PI*.92,thetaLength:Math.PI*.68,ad:"NASDAQ",anim:0,phase:0,boost:1.08,segs:28}),q({cx:55.2,cz:143.6,radius:8.35,y0:4.8,y1:7.4,thetaStart:Math.PI*.92,thetaLength:Math.PI*.68,ad:"ABC_STUDIOS",anim:1,phase:.4,boost:1.04,segs:28}),z({x0:49,z0:149,x1:59,z1:186,nx:-.96,nz:.26,y0:10,y1:36,ad:"LUXURY_WATCH",atlas:2,anim:0,phase:1.1,offset:.85,boost:.98}),z({x0:-12.4,z0:140.7,x1:-13.6,z1:175,nx:1,nz:.02,y0:12,y1:58,ad:"REUTERS",anim:0,phase:.6,offset:.9,boost:1.08}),z({x0:-12.4,z0:141,x1:-13.4,z1:173,nx:1,nz:.02,y0:60,y1:82,ad:"ONE_TS_TECH",anim:0,phase:1.8,offset:.9,boost:.98}),z({x0:-15.5,z0:137.6,x1:-44,z1:137.8,nx:0,nz:-1,y0:12,y1:42,ad:"ALADDIN",anim:3,phase:.9,offset:.9,boost:1}),z({x0:-13.2,z0:-11.5,x1:-12.9,z1:34.5,nx:1,nz:-.01,y0:11.5,y1:31,ad:"LION_KING",anim:3,phase:.3,offset:1.15,boost:1.04}),z({x0:-13.2,z0:-10,x1:-12.9,z1:32,nx:1,nz:-.01,y0:32.5,y1:48,ad:"VIACOM_PARAMOUNT",atlas:3,anim:0,phase:1.4,offset:1.1,boost:1}),z({x0:-23.5,z0:-22.2,x1:-52.5,z1:-22.2,nx:0,nz:-1,y0:11,y1:27,ad:"WICKED",anim:0,phase:2,offset:1.85,boost:.98}),z({x0:-12.7,z0:59,x1:-12.6,z1:86,nx:1,nz:0,y0:11,y1:28,ad:"MOULIN_ROUGE",anim:3,phase:.4,offset:.95,boost:1}),z({x0:-12.6,z0:88,x1:-12.5,z1:117,nx:1,nz:0,y0:11,y1:27,ad:"HARD_ROCK",anim:0,phase:1.7,offset:.95,boost:1.02}),z({x0:-12.6,z0:62,x1:-12.5,z1:114,nx:1,nz:0,y0:29.5,y1:41,ad:"CHICAGO",anim:0,phase:2.5,offset:.9,boost:.95}),z({x0:31.3,z0:59.5,x1:44.5,z1:118.8,nx:-.976,nz:.218,y0:9.2,y1:14.5,ad:"ABC_STUDIOS",anim:1,phase:0,offset:.95,boost:1.05}),z({x0:31.5,z0:60.5,x1:38,z1:90,nx:-.976,nz:.218,y0:16,y1:38,ad:"BUBBA_GUMP",atlas:2,anim:0,phase:1.1,offset:.95,boost:.98}),z({x0:38.4,z0:91.5,x1:44.2,z1:117.5,nx:-.976,nz:.218,y0:16,y1:39,ad:"BOOK_OF_MORMON",atlas:2,anim:3,phase:2.2,offset:.95,boost:.92}),z({x0:32.5,z0:65,x1:43.2,z1:112,nx:-.976,nz:.218,y0:41,y1:60,ad:"SONY_MUSIC",anim:0,phase:.6,offset:.95,boost:.98}),z({x0:21,z0:-21.5,x1:25,z1:2,nx:-.985,nz:.17,y0:9.5,y1:26.5,ad:"MCDONALDS",anim:0,phase:.9,offset:.95,boost:1.02}),z({x0:25.3,z0:3.5,x1:29.2,z1:26,nx:-.985,nz:.17,y0:9.5,y1:26.5,ad:"HAMILTON",anim:3,phase:1.6,offset:.95,boost:.98}),z({x0:21.5,z0:-19,x1:28.8,z1:23,nx:-.985,nz:.17,y0:27.5,y1:36,ad:"ZIPPER_NEWS",atlas:2,anim:1,phase:.5,offset:.95,boost:1.02}),z({x0:16.4,z0:-180,x1:17.6,z1:-151,nx:-.995,nz:.05,y0:12,y1:42,ad:"TSX_STAGE",anim:2,phase:.2,offset:1,boost:1.02}),z({x0:17,z0:-178,x1:17.6,z1:-153,nx:-.995,nz:.05,y0:5.6,y1:11.2,ad:"PALACE_THEATRE",atlas:3,anim:3,phase:.7,offset:1.05,boost:.92}),z({x0:17.1,z0:-150,x1:17.3,z1:-120.5,nx:-1,nz:.01,y0:9,y1:32,ad:"WICKED",anim:0,phase:1.8,offset:.95,boost:1.02}),z({x0:17.1,z0:-148,x1:17.3,z1:-122,nx:-1,nz:.01,y0:33.5,y1:52,ad:"HADESTOWN",atlas:2,anim:0,phase:2.4,offset:.95,boost:.98}),z({x0:17.9,z0:-229,x1:18,z1:-199.8,nx:-1,nz:0,y0:9,y1:35,ad:"HERSHEYS_20TS",anim:0,phase:.3,offset:1,boost:.96}),z({x0:18.2,z0:-199.3,x1:56,z1:-199.3,nx:0,nz:1,y0:9,y1:35,ad:"HERSHEYS_20TS",anim:2,phase:.3,offset:1,boost:.98}),z({x0:18.5,z0:-199.3,x1:52,z1:-199.3,nx:0,nz:1,y0:36.5,y1:54,ad:"ONE_TS_RED",anim:0,phase:1.5,offset:.95,boost:.98}),z({x0:-35.2,z0:-120,x1:-44.6,z1:-162.5,nx:.976,nz:-.216,y0:7.5,y1:21,ad:"CHICAGO",anim:3,phase:1.2,offset:.85,boost:.94}),z({x0:-49.2,z0:-166.5,x1:-52.8,z1:-180,nx:.97,nz:-.24,y0:12,y1:42,ad:"SONY_MUSIC",anim:0,phase:.5,offset:1.8,boost:1}),z({x0:-60,z0:-206,x1:-68.5,z1:-251,nx:.98,nz:-.22,y0:12,y1:25,ad:"MORGAN_STANLEY",atlas:2,anim:1,phase:.2,offset:1,boost:1}),z({x0:-44.5,z0:-280.2,x1:-13.5,z1:-280.2,nx:0,nz:1,y0:8,y1:26,ad:"MMS_WORLD",anim:0,phase:0,offset:1,boost:.96}),z({x0:44.5,z0:230.8,x1:19.2,z1:230.9,nx:0,nz:-1,y0:14,y1:44,ad:"SPORTS_LIVE",atlas:2,anim:0,phase:1.1,offset:.95,boost:1}),z({x0:-14.2,z0:229.1,x1:-48,z1:229.4,nx:0,nz:-1,y0:14,y1:42,ad:"ALADDIN",anim:0,phase:2.3,offset:.95,boost:.98}),z({x0:-52,z0:227.5,x1:-84,z1:227.5,nx:0,nz:-1,y0:6.5,y1:15.5,ad:"ALADDIN",anim:3,phase:.4,offset:.95,boost:1.02});function se(ge,ze=!1){let Xe=0;for(let C of ge)Xe+=C.attributes.position.count;let Qe=new Float32Array(Xe*3),Ze=new Float32Array(Xe*3),ht=new Float32Array(Xe*2),pt=ze?new Float32Array(Xe*4):null,vt=ze?new Float32Array(Xe*3):null,gt=0;for(let C of ge){let De=C.attributes.position.count;Qe.set(C.attributes.position.array,gt*3),C.attributes.normal&&Ze.set(C.attributes.normal.array,gt*3),C.attributes.uv&&ht.set(C.attributes.uv.array,gt*2),ze&&(pt.set(C.attributes.aBounds.array,gt*4),vt.set(C.attributes.aParams.array,gt*3)),gt+=De,C.dispose()}let lt=new bt;return lt.setAttribute("position",new ot(Qe,3)),lt.setAttribute("normal",new ot(Ze,3)),lt.setAttribute("uv",new ot(ht,2)),ze&&(lt.setAttribute("aBounds",new ot(pt,4)),lt.setAttribute("aParams",new ot(vt,3))),lt.computeBoundingSphere(),lt}R.length>0&&e.add(new be(se(R,!1),I));let Se=[[1,u],[2,g],[3,T]];for(let[ge,ze]of Se)L[ge].length>0&&e.add(new be(se(L[ge],!0),E(ze)));i.add(e);let qe=-1,_e=-1,Ve=0;function Ye(ge){let Qe=k.createLinearGradient(0,0,512,512);_e>=0?(Qe.addColorStop(0,"#1a002b"),Qe.addColorStop(.5,"#660048"),Qe.addColorStop(1,"#120024")):Ve>0?(Qe.addColorStop(0,"#ffd000"),Qe.addColorStop(.5,"#ff1860"),Qe.addColorStop(1,"#0099ff")):(Qe.addColorStop(0,"#071232"),Qe.addColorStop(.5,"#1c0c48"),Qe.addColorStop(1,"#3d0838")),k.fillStyle=Qe,k.fillRect(0,0,512,512),k.save(),k.translate(512*.5,512*.48),k.rotate(ge*.35),k.strokeStyle="rgba(255, 225, 110, 0.25)",k.lineWidth=6;for(let Ze=0;Ze<16;Ze++){let ht=Ze/16*Math.PI*2;k.beginPath(),k.moveTo(0,0),k.lineTo(Math.cos(ht)*340,Math.sin(ht)*340),k.stroke()}if(k.restore(),k.textAlign="center",k.textBaseline="middle",_e>=0){let Ze=Math.ceil(_e);k.font='900 42px "Helvetica Neue", Arial, sans-serif',k.fillStyle="#88f0ff",k.fillText("TIMES SQUARE BALL DROP",512*.5,92),k.font='900 220px "Helvetica Neue", Arial, sans-serif',k.fillStyle="#ffe552",k.strokeStyle="#ff0066",k.lineWidth=10,k.strokeText(String(Ze),512*.5,280),k.fillText(String(Ze),512*.5,280),k.font='800 32px "Helvetica Neue", Arial, sans-serif',k.fillStyle="#ffffff",k.fillText("NEW YORK CITY",512*.5,435)}else if(Ve>0)k.font='900 66px "Helvetica Neue", Arial, sans-serif',k.fillStyle="#ffffff",k.fillText("HAPPY",512*.5,130),k.fillText("NEW YEAR!",512*.5,220),k.font='900 135px "Helvetica Neue", Arial, sans-serif',k.fillStyle="#fff066",k.fillText("2027",512*.5,365);else{let Ze=new Date,ht=String(Ze.getHours()).padStart(2,"0"),pt=String(Ze.getMinutes()).padStart(2,"0"),vt=String(Ze.getSeconds()).padStart(2,"0");k.font='800 34px "Helvetica Neue", Arial, sans-serif',k.fillStyle="#ff55aa",k.fillText("WELCOME TO",512*.5,86),k.font='900 64px "Helvetica Neue", Arial, sans-serif',k.fillStyle="#ffffff",k.fillText("TIMES SQUARE",512*.5,165),k.font='900 92px Menlo, "Courier New", monospace',k.fillStyle="#ffd84d",k.fillText(`${ht}:${pt}:${vt}`,512*.5,290),k.fillStyle="#00d8ff",k.fillRect(46,368,420,6),k.font='800 30px "Helvetica Neue", Arial, sans-serif',k.fillStyle="#99f2ff",k.fillText("MANHATTAN \u2022 NEW YORK",512*.5,424)}he.needsUpdate=!0}return Ye(0),{group:e,setBoost(ge){x.uBoost.value=ge},setBallDropState(ge,ze){_e=ge,Ve=ze},update(ge){x.uTime.value=ge,ge-qe>.12&&(qe=ge,Ye(ge))}}}function Ti(i,e,t){let n=document.createElement("canvas");n.width=i,n.height=e;let s=n.getContext("2d");t(s,i,e);let r=new Lt(n);return r.colorSpace=yt,r.anisotropy=8,r}function Ls(i,e){if(e>-162.15+.25||e<-180-.1)return null;let s=Math.max(0,Math.min(1,(-162.15-e)/(-162.15- -180))),r=-20.69+s*(-25.22- -20.69),a=-10.25+s*(-10.46- -10.25);if(i<r-.15||i>a+.15)return null;let o=Math.min(1,s/.86);return .17+Math.min(27,Math.floor(o*27))/27*(4.9-.17)}function w0(i){let e=new Mt;e.name="HeroLandmarks";let t=new Mt,n=-162.15,s=-180,r=.17,a=4.9,o=27,l=2.5,c=n-s-l,h=new Le({color:new ie(13109538),emissive:new ie(16716851),emissiveIntensity:1.45,roughness:.18,metalness:.1,envMapIntensity:1.4}),d=new Le({color:new ie(10355992),emissive:new ie(16714536),emissiveIntensity:1.9,roughness:.22,metalness:.15}),u=new Le({color:1711396,roughness:.42,metalness:.82}),f=new Fi({color:16765142,transparent:!0,opacity:.34,roughness:.08,metalness:.1}),m=[],_=[];for(let P=0;P<o;P++){let K=P/o,re=(P+1)/o,me=n-K*c,xe=n-re*c,Ce=(me+xe)*.5,$e=me-xe,st=(n-Ce)/(n-s),tt=-20.69+st*(-25.22- -20.69),xt=-10.25+st*(-10.46- -10.25),Ut=xt-tt,Fe=(tt+xt)*.5,Vt=r+re*(a-r),Et=(a-r)/o,Un=new Ge(Ut,.06,$e+.02).toNonIndexed();Un.translate(Fe,Vt-.03,Ce),m.push(Un);let Xt=new Ge(Ut,Et,.05).toNonIndexed();Xt.translate(Fe,Vt-Et*.5,me-.025),_.push(Xt)}let p=-10.46- -25.22,g=(-10.46+-25.22)*.5,y=new Ge(p,.14,l+.1).toNonIndexed();y.translate(g,a-.07,s+l*.5),m.push(y);let S=new be(qi(m),h);S.receiveShadow=!0,t.add(S),t.add(new be(qi(_),d));let v=new Le({color:7013908,emissive:13371938,emissiveIntensity:.65,roughness:.22,metalness:.2,side:ln}),w=(P,K,re,me)=>{let xe=new bt;return xe.setAttribute("position",new ut([...P,...K,...re,...P,...re,...me],3)),xe.computeVertexNormals(),new be(xe,v)},T=s+l,x=(n-T)/(n-s),E=-20.69+x*(-25.22- -20.69),I=-10.25+x*(-10.46- -10.25);t.add(w([-10.25,r,n],[-10.46,r,s],[-10.46,a,s],[I,a,T])),t.add(w([-20.69,r,n],[-25.22,r,s],[-25.22,a,s],[E,a,T]));let R=(P,K,re,me)=>{let xe=re-P,Ce=me-K,$e=a-r,st=Math.hypot(xe,Ce,$e),tt=new be(new Ge(.08,.95,st),f);tt.position.set((P+re)*.5,(r+a)*.5+.52,(K+me)*.5),tt.rotation.y=Math.atan2(xe,Ce),tt.rotation.x=Math.atan2($e,Math.hypot(xe,Ce)),t.add(tt)};R(-10.28,n,I,T),R(-20.66,n,E,T);let L=Ti(1024,384,(P,K,re)=>{P.fillStyle="#f5f6fa",P.fillRect(0,0,K,re),P.fillStyle="#d90922",P.fillRect(0,0,K,re*.36),P.font='900 105px "Helvetica Neue", Arial, sans-serif',P.fillStyle="#ffffff",P.textAlign="left",P.textBaseline="middle",P.fillText("tkts",42,re*.18),P.font='700 32px "Helvetica Neue", Arial, sans-serif',P.fillStyle="#ffdce0",P.fillText("DISCOUNT BROADWAY TICKETS \u2022 UP TO 50% OFF TODAY",265,re*.19);let me=["THE LION KING","WICKED","CHICAGO","ALADDIN","MOULIN ROUGE!","HADESTOWN","GREAT GATSBY"];P.fillStyle="#141720",P.fillRect(28,re*.42,K-56,re*.5),me.forEach((xe,Ce)=>{let $e=Ce<4?0:1,st=Ce%4;P.font="800 24px Menlo, monospace",P.fillStyle="#ffdd55",P.fillText(`\u2605 ${xe}`,52+$e*470,re*.5+st*42),P.fillStyle="#55ff99",P.fillText("40\u201350% OFF",325+$e*470,re*.5+st*42)})}),D=new Le({map:L,emissive:new ie(16777215),emissiveMap:L,emissiveIntensity:1.05,roughness:.2}),U=new be(new Ge(p,a-r,.5),D);U.position.set(g,(a+r)*.5,s+.25),t.add(U);let B=new be(new Ge(p,1.15,.08),f);B.position.set(g,a+.58,s+.08),t.add(B);let V=new Le({color:14212324,roughness:.25,metalness:.9}),J=new be(new Ge(p+.1,.07,.12),V);J.position.set(g,a+1.16,s+.08),t.add(J);let G=Ti(256,128,(P,K,re)=>{P.fillStyle="#d90922",P.fillRect(0,0,K,re),P.font='900 88px "Helvetica Neue", Arial, sans-serif',P.fillStyle="#ffffff",P.textAlign="center",P.textBaseline="middle",P.fillText("tkts",K*.5,re*.52)}),z=new be(new Ge(.18,1.4,2.8),new je({map:G}));z.position.set(-10.15,3.6,-177.5),t.add(z),e.add(t);let q=new Le({color:3884864,roughness:.72,metalness:.1}),Q=new Le({color:4017988,roughness:.38,metalness:.78}),k=new Mt;k.position.set(-15.5,.17,-158.8),k.add(ct(new Ge(2.6,.35,2.6),q,0,.175,0)),k.add(ct(new Ge(1.75,1.35,1.65),q,0,1.02,0)),k.add(ct(new Ge(.55,3.6,.38),q,0,3.45,-.35)),k.add(ct(new Ge(1.85,.45,.36),q,0,4.35,-.35));let he=new be(new Rn(.62,.11,8,20),q);he.position.set(0,4.35,-.35),k.add(he),k.add(ct(new Ke(.28,.38,1.45,10),Q,0,2.42,.25)),k.add(ct(new Ke(.24,.27,.55,10),Q,0,3.25,.25)),k.add(ct(new Nt(.18,10,10),Q,0,3.7,.26)),k.add(ct(new Ge(.18,.24,.08),Q,.18,3.1,.45)),e.add(k);let W=new Mt;W.position.set(-11,.17,-124.7),W.add(ct(new Ge(2.1,.32,2.1),q,0,.16,0)),W.add(ct(new Ge(1.25,1.65,1.25),q,0,1.14,0)),W.add(ct(new Ke(.2,.28,1.15,9),Q,0,2.55,0)),W.add(ct(new Ke(.23,.21,.65,9),Q,0,3.35,0)),W.add(ct(new Nt(.16,10,8),Q,0,3.82,0)),W.add(ct(new Ke(.15,.15,.22,10),Q,0,4.02,0)),W.add(ct(new Ke(.26,.26,.04,12),Q,0,3.92,0));let H=ct(new Ke(.025,.025,1.1,6),Q,.32,2.52,.18);H.rotation.z=-.18,W.add(H),e.add(W);let ne=new Mt,de=21.65,ce=162.5,se=110.6,Se=24.5,qe=new Le({color:2501429,roughness:.48,metalness:.85});ne.add(ct(new Ge(11.5,4.2,8.5),qe,de,se+2.1,ce));let _e=new Le({color:13687016,emissive:6724095,emissiveIntensity:.65,roughness:.3,metalness:.85});ne.add(ct(new Ke(.28,.42,Se,12),_e,de,se+4+Se*.5,ce));let Ve=(P,K)=>Ti(512,192,(re,me,xe)=>{re.fillStyle="#070910",re.fillRect(0,0,me,xe),re.font='900 148px "Helvetica Neue", Arial, sans-serif',re.textAlign="center",re.textBaseline="middle",re.strokeStyle=K?"#ffaa00":"#4466aa",re.lineWidth=10,re.strokeText(P,me*.5,xe*.54),re.fillStyle=K?"#fff8cc":"#dceeff",re.fillText(P,me*.5,xe*.54)}),Ye=Ve("2026",!0),ge=Ve("2027",!0),ze=new je({map:Ye,side:ln}),Xe=new be(new Pt(11.2,4),ze);Xe.position.set(de,se+6.4,ce-4.4),Xe.rotation.y=Math.PI,ne.add(Xe);let Qe={uTime:{value:0},uCelebrate:{value:0}},Ze=new Bt({uniforms:Qe,vertexShader:`
      varying vec3 vNormal;
      varying vec3 vPos;
      void main() {
        vNormal = normalize(normal);
        vPos = position;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,fragmentShader:`
      uniform float uTime;
      uniform float uCelebrate;
      varying vec3 vNormal;
      varying vec3 vPos;
      void main() {
        vec3 n = normalize(vPos);
        // Faceted crystalline triangle pattern sparkling across the geodesic sphere!
        float pat1 = sin(n.x * 16.0 + uTime * 3.0) * sin(n.y * 16.0 - uTime * 2.4) * sin(n.z * 16.0 + uTime * 1.9);
        float pat2 = sin((n.x + n.y) * 22.0 + uTime * 4.5);
        float hue = fract(atan(n.z, n.x) / 6.28318 + n.y * 0.5 + uTime * (0.28 + uCelebrate * 0.55));
        vec3 rainbow = 0.55 + 0.45 * cos(6.28318 * (hue + vec3(0.0, 0.33, 0.67)));
        float sparkle = pow(max(0.0, pat1 * 0.5 + 0.5), 3.0) + 0.35 * pow(max(0.0, pat2), 4.0);
        vec3 col = mix(rainbow * 1.4, vec3(2.8, 2.7, 2.5), sparkle * 0.72);
        gl_FragColor = vec4(col * (1.25 + uCelebrate * 0.7), 1.0);
      }
    `}),ht=new be(new Mr(2.15,2),Ze),pt=se+4+Se-1.4,vt=se+9.2;ht.position.set(de,pt,ce),ne.add(ht);let gt=new Hi(16773324,35,55,1.5);gt.position.copy(ht.position),ne.add(gt),e.add(ne);let lt=new Mt;lt.position.set(14.72,.17,105.22),lt.rotation.y=-.11;let C=Ti(1024,448,(P,K,re)=>{P.fillStyle="#090b12",P.fillRect(0,0,K,re);let me=13,xe=re*.76/me;for(let st=0;st<me;st++)P.fillStyle=st%2===0?"#ff1838":"#f2f7ff",P.fillRect(0,st*xe,K,xe*.74);let Ce=K*.4,$e=xe*7;P.fillStyle="#0a2ad8",P.fillRect(0,0,Ce,$e),P.fillStyle="#ffffff";for(let st=0;st<5;st++)for(let tt=0;tt<6;tt++)P.beginPath(),P.arc(Ce*(.09+tt*.162),$e*(.12+st*.19),7.5,0,Math.PI*2),P.fill();P.fillStyle="#141926",P.fillRect(0,re*.76,K,re*.24),P.font='900 44px "Helvetica Neue", Arial, sans-serif',P.fillStyle="#ffffff",P.textAlign="center",P.textBaseline="middle",P.fillText("U.S. ARMED FORCES RECRUITING STATION",K*.5,re*.88)}),De=new Le({map:C,emissive:new ie(16777215),emissiveMap:C,emissiveIntensity:1.45,roughness:.22,metalness:.3}),Te=new Le({color:3883600,roughness:.32,metalness:.88});lt.add(ct(new Ge(3.5,5.4,11.6),Te,0,2.7,0));let we=new be(new Pt(11.4,5.1),De);we.position.set(-1.79,2.75,0),we.rotation.y=-Math.PI/2,lt.add(we);let le=new be(new Pt(11.4,5.1),De);le.position.set(1.79,2.75,0),le.rotation.y=Math.PI/2,lt.add(le);let at=Ti(384,512,(P,K,re)=>{P.fillStyle="#0e1424",P.fillRect(0,0,K,re),P.fillStyle="#0a2ad8",P.fillRect(16,18,K-32,92),P.fillStyle="#ff1838",P.fillRect(16,114,K-32,14),P.fillStyle="#ffffff",P.fillRect(16,132,K-32,10),P.font='900 32px "Helvetica Neue", Arial, sans-serif',P.fillStyle="#ffffff",P.textAlign="center",P.fillText("U.S. ARMED",K*.5,58),P.fillText("FORCES",K*.5,96);let me=P.createLinearGradient(0,165,0,re-22);me.addColorStop(0,"#c8e4ff"),me.addColorStop(.55,"#3b5c8a"),me.addColorStop(1,"#121a2a"),P.fillStyle=me,P.fillRect(36,172,K-72,re-196),P.strokeStyle="#5c667a",P.lineWidth=8,P.strokeRect(36,172,K-72,re-196),P.beginPath(),P.moveTo(K*.5,172),P.lineTo(K*.5,re-24),P.stroke(),P.font="900 40px Georgia, serif",P.fillStyle="#ffdf66",P.fillText("\u2605 \u2605 \u2605",K*.5,232)}),Ue=new Le({map:at,emissive:new ie(16777215),emissiveMap:at,emissiveIntensity:1.05,roughness:.25,metalness:.4}),He=new be(new Pt(3.4,5.2),Ue);He.position.set(0,2.7,-5.84),He.rotation.y=Math.PI;let A=new be(new Pt(3.4,5.2),Ue);A.position.set(0,2.7,5.84),lt.add(He,A),lt.add(ct(new Ge(3.8,.25,12),Te,0,5.5,0)),e.add(lt);let M=new Mt;M.position.set(18.95,.17,144.03);let X=new Le({color:1712172,roughness:.45,metalness:.6});M.add(ct(new Ge(8.8,4.1,14.6),X,0,2.05,0));let ue=Ti(1024,192,(P,K,re)=>{P.fillStyle="#06266e",P.fillRect(0,0,K,re),P.fillStyle="#0088ff",P.fillRect(0,0,K,18),P.fillRect(0,re-18,K,18),P.font='900 72px "Helvetica Neue", Arial, sans-serif',P.fillStyle="#ffffff",P.textAlign="center",P.textBaseline="middle",P.fillText("NYPD  \u2022  TIMES SQUARE",K*.5,re*.52)}),ae=new Le({map:ue,emissive:new ie(16777215),emissiveMap:ue,emissiveIntensity:1.5,roughness:.2});M.add(ct(new Pt(8.9,1.35),ae,0,3.35,-7.36,0,Math.PI)),M.add(ct(new Pt(14.7,1.35),ae,-4.46,3.35,0,0,-Math.PI/2)),M.add(ct(new Pt(14.7,1.35),ae,4.46,3.35,0,0,Math.PI/2));let oe=Ti(512,256,(P,K,re)=>{P.fillStyle="#121824",P.fillRect(0,0,K,re);let me=P.createLinearGradient(0,20,0,re-16);me.addColorStop(0,"#a8d4ff"),me.addColorStop(.55,"#2b5899"),me.addColorStop(1,"#0d1a30");for(let xe of[24,152,280,396])P.fillStyle=me,P.fillRect(xe,22,100,re-42),P.strokeStyle="#3d4c66",P.lineWidth=6,P.strokeRect(xe,22,100,re-42);P.fillStyle="#ffd040",P.beginPath(),P.arc(K*.5,92,28,0,Math.PI*2),P.fill(),P.fillStyle="#082a78",P.beginPath(),P.arc(K*.5,92,21,0,Math.PI*2),P.fill(),P.font='900 18px "Helvetica Neue", Arial, sans-serif',P.fillStyle="#ffffff",P.textAlign="center",P.fillText("POLICE",K*.5,98),P.font='800 22px "Helvetica Neue", Arial, sans-serif',P.fillStyle="#dceeff",P.fillText("1479 BROADWAY \u2022 PRECINCT SUBSTATION",K*.5,238)}),ve=new Le({map:oe,emissive:new ie(16777215),emissiveMap:oe,emissiveIntensity:.72,roughness:.16,metalness:.45});M.add(ct(new Pt(8.6,2.45),ve,0,1.38,-7.35,0,Math.PI)),M.add(ct(new Pt(14.2,2.45),ve,-4.45,1.38,0,0,-Math.PI/2)),M.add(ct(new Pt(14.2,2.45),ve,4.45,1.38,0,0,Math.PI/2)),M.add(ct(new Nt(.18,8,6),new je({color:new ie(.2,.9,3.6)}),-4.2,4.25,-7.1)),M.add(ct(new Nt(.18,8,6),new je({color:new ie(3.4,.2,.2)}),4.2,4.25,-7.1)),e.add(M);let ee=new Mt;ee.position.set(-32,119,88);let te=new Le({color:10194297,roughness:.72,metalness:.12});ee.add(ct(new Ge(12.8,13,12.8),te,0,6.5,0)),ee.add(ct(new Ke(3.2,5.4,5.2,8),te,0,15.6,0));let Me=new Le({color:16773320,emissive:16764006,emissiveIntensity:2.1,roughness:.15,metalness:.1});ee.add(ct(new Nt(2.65,18,14),Me,0,20.5,0));let Oe=new Le({color:2761758,roughness:.4,metalness:.8});for(let P=0;P<4;P++){let K=new be(new Rn(2.68,.08,6,24),Oe);K.position.set(0,20.5,0),K.rotation.y=P*Math.PI/4,ee.add(K)}let N=document.createElement("canvas");N.width=256,N.height=256;let Z=N.getContext("2d"),fe=new Lt(N);fe.colorSpace=yt;let ye=new je({map:fe}),Re=new dr(4.4,28),Pe=[[6.5,6.8,0,Math.PI/2],[-6.5,6.8,0,-Math.PI/2],[0,6.8,-6.5,Math.PI],[0,6.8,6.5,0]];for(let[P,K,re,me]of Pe){let xe=new be(Re,ye);xe.position.set(P,K,re),xe.rotation.y=me,ee.add(xe)}e.add(ee);let We=new Mt;We.position.set(-11.2,10.5,108),We.rotation.y=Math.PI*.28,We.rotation.z=-.18;let pe=new Le({color:14227480,emissive:16720401,emissiveIntensity:1.35,roughness:.2,metalness:.5}),nt=new Le({color:16765517,emissive:16755234,emissiveIntensity:1.1,roughness:.3,metalness:.6});We.add(ct(new Ke(1.4,1.6,.35,16),pe,0,-1.8,0,Math.PI/2,0)),We.add(ct(new Ke(1.05,1.15,.35,16),pe,0,-.2,0,Math.PI/2,0)),We.add(ct(new Ge(.45,5.2,.25),nt,0,2.8,0)),We.add(ct(new Ge(.95,1.3,.28),pe,0,5.7,0)),e.add(We);let Be=new Mt;Be.position.set(82,245,166),Be.add(ct(new Ke(.35,1.45,96,12),qe,0,48,0));let Ie=new je({color:new ie(1.4,2.2,3.2)});for(let P=14;P<=82;P+=16){let K=1.4-P/96*.9;Be.add(ct(new Rn(K+.3,.14,6,16),Ie,0,P,0,Math.PI/2,0))}e.add(Be);let it=new Le({color:1777707,emissive:1849963,emissiveIntensity:.45,roughness:.35,metalness:.78}),Ht=ct(new Ge(36,14,4.5),it,-54,223,-4);Ht.rotation.z=.16;let on=ct(new Ge(36,14,4.5),it,-54,223,22);on.rotation.z=-.16,e.add(Ht,on);let wi=new Mt;wi.position.set(16.2,11.2,-165.5),wi.add(ct(new Ge(2.6,.45,14),u,0,0,0));let Ns=new je({color:new ie(2.4,1.4,2.8)});wi.add(ct(new Ge(.18,.25,13.8),Ns,-1.25,.1,0)),e.add(wi);let Rl=new Le({color:1328427,roughness:.45,metalness:.75}),Qr=new je({color:new ie(.35,2.2,.75)}),jr=new je({color:new ie(2.4,2.35,2.1)}),Ln=Ti(512,128,(P,K,re)=>{P.fillStyle="#0c0d10",P.fillRect(0,0,K,re),P.fillStyle="#ffffff",P.fillRect(0,6,K,4),P.font='800 32px "Helvetica Neue", Arial, sans-serif',P.fillStyle="#ffffff",P.textAlign="left",P.textBaseline="middle",P.fillText("TIMES SQ \u2013 42 ST",18,42),[["1","#ee352e","#fff"],["2","#ee352e","#fff"],["3","#ee352e","#fff"],["7","#b933ad","#fff"],["N","#fccc0a","#000"],["Q","#fccc0a","#000"],["R","#fccc0a","#000"],["W","#fccc0a","#000"],["S","#808183","#fff"]].forEach(([xe,Ce,$e],st)=>{let tt=34+st*52;P.fillStyle=Ce,P.beginPath(),P.arc(tt,90,20,0,Math.PI*2),P.fill(),P.font='900 24px "Helvetica Neue", Arial, sans-serif',P.fillStyle=$e,P.textAlign="center",P.fillText(xe,tt,92)})}),Ds=new Le({map:Ln,emissive:new ie(16777215),emissiveMap:Ln,emissiveIntensity:.75,roughness:.35}),Nn=[],Us=[],Ai=[],Os=[],Fs=[],rn=(P,K,re,me,xe,Ce,$e,st)=>{let tt=K.toNonIndexed();st&&tt.rotateY(Math.PI),tt.translate(Ce+(st?-re:re),.17+me,$e+(st?-xe:xe)),P.push(tt)};for(let P=0;P<It.subways.length;P++){let[K,re]=It.subways[P],me=K<0;rn(Us,new Ge(2.1,.08,4.4),0,.04,0,K,re,me),rn(Nn,new Ge(.08,1.05,4.4),-1.05,.52,0,K,re,me),rn(Nn,new Ge(.08,1.05,4.4),1.05,.52,0,K,re,me),rn(Nn,new Ge(2.18,1.05,.08),0,.52,-2.2,K,re,me),rn(Nn,new Ke(.06,.07,3,8),-1.05,1.5,2.15,K,re,me),rn(Nn,new Ke(.06,.07,3,8),1.05,1.5,2.15,K,re,me),rn(Ai,new Ge(2.35,.58,.14),0,2.65,2.15,K,re,me),rn(Os,new Nt(.18,8,6),-1.05,3.16,2.15,K,re,me),rn(Fs,new Nt(.18,8,6),1.05,3.16,2.15,K,re,me)}Nn.length>0&&(e.add(new be(qi(Us),new Le({color:329224,roughness:.9}))),e.add(new be(qi(Nn),Rl)),e.add(new be(qi(Ai),Ds)),e.add(new be(qi(Os),Qr)),e.add(new be(qi(Fs),jr))),i.add(e);let ea=-1;function Bs(){let P=new Date,K=P.getSeconds();if(K===ea)return;ea=K;let re=256,me=256,xe=128,Ce=128;Z.fillStyle="#fff3cf",Z.fillRect(0,0,re,me),Z.strokeStyle="#33291e",Z.lineWidth=14,Z.beginPath(),Z.arc(xe,Ce,118,0,Math.PI*2),Z.stroke(),Z.fillStyle="#241c14";for(let xt=0;xt<12;xt++){let Ut=xt/12*Math.PI*2-Math.PI/2,Fe=xe+Math.cos(Ut)*92,Vt=Ce+Math.sin(Ut)*92;Z.beginPath(),Z.arc(Fe,Vt,xt%3===0?9:6,0,Math.PI*2),Z.fill()}let $e=P.getHours()%12+P.getMinutes()/60,st=P.getMinutes()+K/60,tt=(xt,Ut,Fe)=>{Z.strokeStyle="#14100c",Z.lineWidth=Fe,Z.lineCap="round",Z.beginPath(),Z.moveTo(xe,Ce),Z.lineTo(xe+Math.cos(xt)*Ut,Ce+Math.sin(xt)*Ut),Z.stroke()};tt($e/12*Math.PI*2-Math.PI/2,58,10),tt(st/60*Math.PI*2-Math.PI/2,86,6),Z.fillStyle="#14100c",Z.beginPath(),Z.arc(xe,Ce,8,0,Math.PI*2),Z.fill(),fe.needsUpdate=!0}Bs();let Ri=900,Cl=new Pt(.28,.16),Pl=new je({color:16777215,side:ln}),Dn=new Rt(Cl,Pl,Ri);Dn.visible=!1;let $i=[],b=[16720486,16766720,58879,4521864,16777215,16742178,13387007],F=new ie;for(let P=0;P<Ri;P++)$i.push({x:0,y:0,z:0,vx:0,vy:0,vz:0,rx:Math.random()*6,ry:Math.random()*6,rz:Math.random()*6,spin:2+Math.random()*5}),F.setHex(b[P%b.length]),Dn.setColorAt(P,F);Dn.instanceColor.needsUpdate=!0,i.add(Dn);let j=!1,Y=-1,$=0,Ae=new Ct;function ke(P){j=!0,Y=10,$=0,ze.map=Ye,ze.needsUpdate=!0;let K=P?P.x:0,re=P?P.z:-40;for(let me=0;me<Ri;me++){let xe=$i[me];xe.x=K+(Math.random()-.5)*90,xe.y=28+Math.random()*55,xe.z=re+(Math.random()-.5)*140,xe.vx=(Math.random()-.5)*2.4,xe.vy=-(2.2+Math.random()*3),xe.vz=(Math.random()-.5)*2.4}}return{group:e,triggerBallDrop:ke,getBallDropState(){return{countdown:Y,celebrate:$}},update(P,K,re){if(Bs(),Qe.uTime.value=P,ht.rotation.y=P*.45,j){Y-=K;let me=Math.max(0,Math.min(1,1-Y/10));ht.position.y=pt+(vt-pt)*me,gt.position.copy(ht.position),Y<=0&&(j=!1,Y=-1,$=14,ze.map=ge,ze.needsUpdate=!0,Dn.visible=!0)}else if($>0){$-=K,Qe.uCelebrate.value=Math.min(1,$/3);for(let me=0;me<Ri;me++){let xe=$i[me];xe.x+=(xe.vx+Math.sin(P*2.2+me)*1.4)*K,xe.y+=xe.vy*K,xe.z+=(xe.vz+Math.cos(P*1.8+me*.7)*1.4)*K,xe.y<.3&&(xe.y=45+Math.random()*25),xe.rx+=xe.spin*K,xe.ry+=xe.spin*.7*K,Ae.position.set(xe.x,xe.y,xe.z),Ae.rotation.set(xe.rx,xe.ry,xe.rz),Ae.updateMatrix(),Dn.setMatrixAt(me,Ae.matrix)}Dn.instanceMatrix.needsUpdate=!0,$<=0&&(Dn.visible=!1,Qe.uCelebrate.value=0,ht.position.y=pt,gt.position.copy(ht.position))}re&&re.setBallDropState(Y,$)}}}function ct(i,e,t,n,s,r=0,a=0,o=0){let l=new be(i,e);return l.position.set(t,n,s),(r||a||o)&&l.rotation.set(r,a,o),l}function qi(i){let e=0;for(let o of i)e+=o.attributes.position.count;let t=new Float32Array(e*3),n=new Float32Array(e*3),s=new Float32Array(e*2),r=0;for(let o of i){let l=o.attributes.position.count;t.set(o.attributes.position.array,r*3),o.attributes.normal&&n.set(o.attributes.normal.array,r*3),o.attributes.uv&&s.set(o.attributes.uv.array,r*2),r+=l,o.dispose()}let a=new bt;return a.setAttribute("position",new ot(t,3)),a.setAttribute("normal",new ot(n,3)),a.setAttribute("uv",new ot(s,2)),a.computeBoundingSphere(),a}var Sl=class{constructor(){this.time=4}update(e){this.time=(this.time+e)%38}getPhase(e=0){let t=Math.round((e+200)/80),n=((this.time-t*1.4)%38+38)%38,s="red",r="red",a="dont",o="dont";return n<20?(s="green",o=n<14?"walk":Math.floor(n*2.5)%2===0?"flash":"off"):n<23?s="yellow":n<24.5||(n<34.5?(r="green",a=n<31?"walk":Math.floor(n*2.5)%2===0?"flash":"off"):n<37&&(r="yellow")),{ave:s,cross:r,pedCrossAve:a,pedCrossStreet:o,localT:n}}};function Jr(i,e="#0b6633",t="#ffffff",n=256,s=64){let r=document.createElement("canvas");r.width=n,r.height=s;let a=r.getContext("2d");a.fillStyle=e,a.fillRect(0,0,n,s),a.strokeStyle=t,a.lineWidth=4,a.strokeRect(4,4,n-8,s-8),a.font=`900 ${Math.round(s*.56)}px "Helvetica Neue", Arial, sans-serif`,a.fillStyle=t,a.textAlign="center",a.textBaseline="middle",a.fillText(i,n*.5,s*.53);let o=new Lt(r);return o.colorSpace=yt,o}function Vm(){let e=document.createElement("canvas");e.width=128,e.height=128;let t=e.getContext("2d"),n=t.createRadialGradient(128*.5,128*.5,4,128*.5,128*.5,128*.5);n.addColorStop(0,"rgba(235, 240, 255, 0.52)"),n.addColorStop(.45,"rgba(210, 222, 245, 0.24)"),n.addColorStop(1,"rgba(200, 215, 240, 0.0)"),t.fillStyle=n,t.fillRect(0,0,128,128);let s=new Lt(e);return s.colorSpace=yt,s}function R0(i,e){let t=new Mt;t.name="TimesSquareStreetscape";let n=new Le({color:2237998,roughness:.42,metalness:.82}),s=new Le({color:15247378,roughness:.38,metalness:.35}),r=new Le({color:11383999,roughness:.28,metalness:.9}),a=new je({color:new ie(2.6,2.25,1.65)}),o=new Ct,l=[],c=It.avenues["7th"];for(let C=-260;C<=250;C+=26)It.crossStreets.some(De=>Math.abs(C-De.z)<De.width*.5+3.5)||(l.push([c.x-c.width*.5-.65,C,Math.PI*.5]),l.push([c.x+c.width*.5+.65,C,-Math.PI*.5]));for(let C of[-90,-55,-28,42,78,118])l.push([C,213.5-10.2,0]),l.push([C,213.5+10.2,Math.PI]);for(let[C,De,Te]of[[-28,-148,.2],[-22,-130,.2],[-15,-75,.1],[-12,-52,.1],[20,-4,-.15],[24,24,-.15],[24,78,-.15],[32,110,-.15]])l.push([C,De,Te]);let h=new Rt(new Ke(.09,.14,8.6,8),n,l.length),d=new Rt(new Ke(.055,.07,2.3,6),n,l.length),u=new Rt(new Ge(.38,.16,.72),a,l.length);l.forEach(([C,De,Te],we)=>{o.position.set(C,4.46,De),o.rotation.set(0,Te,0),o.updateMatrix(),h.setMatrixAt(we,o.matrix);let le=Math.sin(Te),at=Math.cos(Te);o.position.set(C+le*1.05,8.55,De+at*1.05),o.rotation.set(Math.PI*.44,Te,0),o.updateMatrix(),d.setMatrixAt(we,o.matrix),o.position.set(C+le*2.05,8.7,De+at*2.05),o.rotation.set(0,Te,0),o.updateMatrix(),u.setMatrixAt(we,o.matrix)}),h.instanceMatrix.needsUpdate=!0,d.instanceMatrix.needsUpdate=!0,u.instanceMatrix.needsUpdate=!0,t.add(h,d,u);let f=[],m=new Nt(.14,8,6),_=new Ge(.38,1.05,.34),p=new Ke(.12,.16,6.8,8),g=new Ke(.075,.1,5.4,8),y=Jr("7 AV","#0b6633","#ffffff",256,64),S=Jr("BROADWAY","#0b6633","#ffffff",256,64),v=Jr("ONE WAY \u2192","#111318","#ffffff",256,72);for(let C of It.crossStreets){if(C.num<42||C.num>48)continue;let De=C.z,Te=C.width*.5,we=c.width*.5,le=Jr(C.name,"#0b6633","#ffffff",256,64),at=[{x:c.x-we-.85,z:De+Te+.85,armDirX:1,armDirZ:0,faceAve:!0},{x:c.x+we+.85,z:De-Te-.85,armDirX:-1,armDirZ:0,faceAve:!1}],Ue=new je({color:2229252}),He=new je({color:2234884}),A=new je({color:270862}),M=new je({color:2229252}),X=new je({color:2234884}),ue=new je({color:270862}),ae=new je({color:16733457});f.push({z:De,aveRed:Ue,aveYel:He,aveGrn:A,crsRed:M,crsYel:X,crsGrn:ue,pedAveMat:ae});for(let oe of at){let ve=new be(p,n);ve.position.set(oe.x,3.55,oe.z),t.add(ve);let ee=new be(g,n);ee.rotation.z=Math.PI*.5,ee.position.set(oe.x+oe.armDirX*2.6,6.35,oe.z),t.add(ee);let te=oe.x+oe.armDirX*4.5,Me=new be(_,s);Me.position.set(te,5.78,oe.z),t.add(Me);let Oe=new be(m,Ue);Oe.position.set(te,6.08,oe.z-.16);let N=new be(m,He);N.position.set(te,5.78,oe.z-.16);let Z=new be(m,A);Z.position.set(te,5.48,oe.z-.16),t.add(Oe,N,Z);let fe=new be(_,s);fe.position.set(oe.x,4.15,oe.z),t.add(fe);let ye=oe.armDirX>0?.17:-.17,Re=new be(m,M);Re.position.set(oe.x+ye,4.45,oe.z);let Pe=new be(m,X);Pe.position.set(oe.x+ye,4.15,oe.z);let We=new be(m,ue);We.position.set(oe.x+ye,3.85,oe.z),t.add(Re,Pe,We);let pe=new be(new Ge(.32,.36,.28),n);pe.position.set(oe.x+oe.armDirX*.24,2.85,oe.z);let nt=new be(new Pt(.24,.26),ae);nt.position.set(oe.x+oe.armDirX*.41,2.85,oe.z),nt.rotation.y=oe.armDirX>0?Math.PI*.5:-Math.PI*.5,t.add(pe,nt);let Be=new be(new Ge(1.45,.34,.04),new je({map:le}));Be.position.set(oe.x,4.95,oe.z);let Ie=new be(new Ge(.04,.34,1.25),new je({map:oe.faceAve?y:S}));if(Ie.position.set(oe.x,5.32,oe.z),t.add(Be,Ie),C.num!==42){let it=new be(new Ge(.95,.3,.03),new je({map:v}));it.position.set(oe.x,3.42,oe.z),C.oneway<0&&(it.rotation.y=Math.PI),t.add(it)}}}let w=[],T=[{x:-6.1,z0:-184,z1:-118,step:2.3},{x:-6.1,z0:-104,z1:-38,step:2.3},{x:11.6,z0:-24,z1:42,step:2.3},{x:11.6,z0:55,z1:121,step:2.3},{x:11.6,z0:135,z1:202,step:2.3}];for(let C of T)for(let De=C.z0;De<=C.z1;De+=C.step)w.push([C.x,De]);for(let[C,De,Te]of[[-118.2,-32,-8],[-104.5,-31,-8],[-38,-20,-8],[-24.8,13.5,22],[42,13.5,28],[54.6,13.5,30],[121.8,13.5,40],[134.5,13.5,44]])for(let we=De;we<=Te;we+=2.2)w.push([we,C]);let x=new Rt(new Ke(.11,.12,.96,8),r,w.length);w.forEach(([C,De],Te)=>{o.position.set(C,.64,De),o.rotation.set(0,0,0),o.updateMatrix(),x.setMatrixAt(Te,o.matrix)}),x.instanceMatrix.needsUpdate=!0,t.add(x);let E=[[-19,-148],[-13,-144],[-22,-138],[-15,-135],[-25,-128],[-18,-126],[-16,-94],[-11,-82],[-18,-76],[-13,-64],[-17,-54],[-12,-46],[16,-12],[20,-2],[17,10],[21,20],[18,30],[18,66],[23,74],[19,82],[25,88],[24,114],[32,146],[36,158],[38,172],[42,186]],I=new Le({color:13178920,roughness:.42,metalness:.25}),R=new Rt(new Ke(.46,.46,.05,12),I,E.length),L=new Rt(new Ke(.04,.06,.74,6),n,E.length),D=new Rt(new Ge(.42,.05,.42),I,E.length*2),U=new Rt(new Ge(.42,.45,.05),I,E.length*2);E.forEach(([C,De],Te)=>{o.position.set(C,.92,De),o.rotation.set(0,0,0),o.updateMatrix(),R.setMatrixAt(Te,o.matrix),o.position.set(C,.54,De),o.updateMatrix(),L.setMatrixAt(Te,o.matrix);for(let we=0;we<2;we++){let le=Te*.7+we*Math.PI,at=C+Math.cos(le)*.76,Ue=De+Math.sin(le)*.76;o.position.set(at,.62,Ue),o.rotation.set(0,-le+Math.PI*.5,0),o.updateMatrix(),D.setMatrixAt(Te*2+we,o.matrix),o.position.set(at+Math.cos(le)*.19,.86,Ue+Math.sin(le)*.19),o.updateMatrix(),U.setMatrixAt(Te*2+we,o.matrix)}}),R.instanceMatrix.needsUpdate=!0,L.instanceMatrix.needsUpdate=!0,D.instanceMatrix.needsUpdate=!0,U.instanceMatrix.needsUpdate=!0,t.add(R,L,D,U);let B=new Le({color:3619910,roughness:.48,metalness:.18}),V=[[-9.2,-152,.05],[-9.2,-138,.05],[-9,-72,.08],[-9,-56,.08],[14.2,4,-.14],[14.6,22,-.14],[14.8,72,-.14],[27,152,-.22]],J=new Rt(new Ge(.85,.52,5.2),B,V.length);V.forEach(([C,De,Te],we)=>{o.position.set(C,.43,De),o.rotation.set(0,Te,0),o.updateMatrix(),J.setMatrixAt(we,o.matrix)}),J.instanceMatrix.needsUpdate=!0,t.add(J);let G=(()=>{let C=document.createElement("canvas");C.width=128,C.height=256;let De=C.getContext("2d");for(let we=0;we<256;we+=32)De.fillStyle=we/32%2===0?"#ff5514":"#f2f2f4",De.fillRect(0,we,128,32);let Te=new Lt(C);return Te.colorSpace=yt,Te})(),z=new Le({map:G,roughness:.55}),q=[{x:-1.8,z:-86,hasStack:!0},{x:6.4,z:22,hasStack:!0},{x:-2.2,z:162,hasStack:!0},{x:34,z:207,hasStack:!1},{x:-26,z:-113,hasStack:!1}];for(let C of q)if(C.hasStack){let De=new be(new Ke(.42,.58,.4,12),z);De.position.set(C.x,.2,C.z);let Te=new be(new Ke(.26,.3,3.1,12),z);Te.position.set(C.x,1.75,C.z),t.add(De,Te)}let Q=22,k=q.length*Q,he=new Float32Array(k*3),W=new Float32Array(k),H=[];for(let C=0;C<q.length;C++){let De=q[C];for(let Te=0;Te<Q;Te++){let we=C*Q+Te;H.push([De.x,De.hasStack?3.25:.25,De.z,(Math.random()-.5)*.5]),W[we]=Te/Q,he[we*3]=De.x,he[we*3+1]=3.25,he[we*3+2]=De.z}}let ne=new bt;ne.setAttribute("position",new ot(he,3));let de=new gs({map:Vm(),size:5.4,transparent:!0,opacity:.42,depthWrite:!1,blending:vi,color:14477055}),ce=new lr(ne,de);t.add(ce);let se=[{x:14.5,z:-116.5,ry:0,label:"HALAL \u2022 GYRO"},{x:-11,z:53.2,ry:Math.PI,label:"NYC HOT DOGS"},{x:15.2,z:42.5,ry:Math.PI*.5,label:"PRETZELS \u2022 NUTS"},{x:-10.8,z:133.5,ry:0,label:"HALAL \u2022 COFFEE"}],Se=new Le({color:13160408,roughness:.22,metalness:.92}),qe=new Le({color:15082537,roughness:.6}),_e=new Le({color:16762900,roughness:.6});for(let C=0;C<se.length;C++){let De=se[C],Te=new Mt;Te.position.set(De.x,.17,De.z),Te.rotation.y=De.ry,Te.add(A0(2.2,1.35,1.15,Se,0,.92,0));let we=Jr(De.label,C%2===0?"#d92218":"#0b4499","#ffeb66",256,64),le=new be(new Ge(2.05,.46,.06),new je({map:we}));le.position.set(0,1.32,.6),Te.add(le),Te.add(A0(1.85,.42,.95,new je({color:new ie(1.9,1.45,.8)}),0,1.82,0)),Te.add(ah(.04,.04,2.7,n,0,1.5,0));let at=new be(new Ui(1.65,.55,8),C%2===0?qe:_e);at.position.set(0,2.85,0),Te.add(at),Te.add(ah(.32,.32,.1,n,-.75,.32,.62,Math.PI*.5)),Te.add(ah(.32,.32,.1,n,.75,.32,.62,Math.PI*.5)),t.add(Te)}let Ve=[[-6.6,-155],[12.1,-136],[-6.6,-65],[12.1,-60],[-6.6,12],[12.1,22],[-6.6,86],[12.1,88],[-6.6,165],[12.1,168]],Ye=new Le({color:12106948,roughness:.45,metalness:.75}),ge=new Rt(new Ke(.16,.19,.85,8),Ye,Ve.length);Ve.forEach(([C,De],Te)=>{o.position.set(C,.58,De),o.rotation.set(0,0,0),o.updateMatrix(),ge.setMatrixAt(Te,o.matrix)}),ge.instanceMatrix.needsUpdate=!0,t.add(ge);let ze=[[-7.2,-182],[-7.2,-120],[12.8,-118],[-7.2,-102],[12.8,-40],[-7.2,-38],[12.8,-24],[12.8,42],[-7.2,54],[12.8,120],[12.8,136],[-7.2,202]],Xe=new Le({color:1985582,roughness:.65,metalness:.45}),Qe=new Rt(new Ke(.28,.24,.88,10),Xe,ze.length);ze.forEach(([C,De],Te)=>{o.position.set(C,.6,De),o.rotation.set(0,0,0),o.updateMatrix(),Qe.setMatrixAt(Te,o.matrix)}),Qe.instanceMatrix.needsUpdate=!0,t.add(Qe),i.add(t);let Ze=new ie(3.6,.14,.1),ht=new ie(3.4,2.25,.12),pt=new ie(.12,3.3,.68),vt=new ie(.08,.08,.08),gt=new ie(2.4,2.5,2.6),lt=new ie(2.8,.55,.08);return{group:t,update(C,De){for(let we of f){let le=e.getPhase(we.z);we.aveRed.color.copy(le.ave==="red"?Ze:vt),we.aveYel.color.copy(le.ave==="yellow"?ht:vt),we.aveGrn.color.copy(le.ave==="green"?pt:vt),we.crsRed.color.copy(le.cross==="red"?Ze:vt),we.crsYel.color.copy(le.cross==="yellow"?ht:vt),we.crsGrn.color.copy(le.cross==="green"?pt:vt),we.pedAveMat.color.copy(le.pedCrossAve==="walk"?gt:le.pedCrossAve==="off"?vt:lt)}let Te=ne.attributes.position;for(let we=0;we<k;we++){W[we]=(W[we]+De*.24)%1;let le=W[we],[at,Ue,He,A]=H[we],M=le*11.5,X=Math.sin(C*.9+we*.6)*(.4+le*1.9)+le*1.4,ue=Math.cos(C*.7+we*.4)*(.3+le*1.5)+A*le*2;Te.setXYZ(we,at+X,Ue+M,He+ue)}Te.needsUpdate=!0}}}function A0(i,e,t,n,s,r,a){let o=new be(new Ge(i,e,t),n);return o.position.set(s,r,a),o}function ah(i,e,t,n,s,r,a,o=0){let l=new be(new Ke(i,e,t,10),n);return l.position.set(s,r,a),o&&(l.rotation.x=o),l}function In(i,e,t){let n=document.createElement("canvas");n.width=i,n.height=e,t(n.getContext("2d"),i,e);let s=new Lt(n);return s.colorSpace=yt,s}var C0=new Map;function oh(i,e,t){let n=`${i.toFixed(2)}_${e.toFixed(2)}_${t.toFixed(2)}`,s=C0.get(n);return s||(s=new Ge(i,e,t),C0.set(n,s)),s}function Wm(i){let e=0;for(let o of i)e+=o.attributes.position.count;let t=new Float32Array(e*3),n=new Float32Array(e*3),s=new Float32Array(e*2),r=0;for(let o of i){let l=o.attributes.position.count;t.set(o.attributes.position.array,r*3),o.attributes.normal&&n.set(o.attributes.normal.array,r*3),o.attributes.uv&&s.set(o.attributes.uv.array,r*2),r+=l,o.dispose()}let a=new bt;return a.setAttribute("position",new ot(t,3)),a.setAttribute("normal",new ot(n,3)),a.setAttribute("uv",new ot(s,2)),a.computeBoundingSphere(),a}function ft(i,e,t,n,s,r,a=0){let o=new Ge(i,e,t).toNonIndexed();return a&&o.rotateX(a),o.translate(n,s,r),o}var bl=null;function P0(){if(bl)return bl;let i=new Ke(.34,.34,.24,12);i.rotateZ(Math.PI*.5);let e=new Ke(.2,.2,.255,8);e.rotateZ(Math.PI*.5);let t=new Le({color:1316120,roughness:.85,metalness:.1}),n=new Le({color:12239564,roughness:.26,metalness:.9}),s=new Le({color:725534,roughness:.08,metalness:.85,envMapIntensity:1.8}),r=new Fi({color:11195647,transparent:!0,opacity:.16,roughness:.05,metalness:.1,depthWrite:!1}),a=new Le({color:1447966,roughness:.55,metalness:.4}),o=new Le({color:14476010,roughness:.16,metalness:.96}),l=new je({color:new ie(3,2.75,2.1)}),c=new je({color:new ie(1.4,.08,.06)}),h=new je({color:new ie(3.8,.14,.09)}),d=new je({color:new ie(2.4,1.35,.08)}),u=In(256,64,(W,H,ne)=>{W.fillStyle="#f5b800",W.fillRect(0,0,H,ne);for(let de=0;de<H;de+=16)W.fillStyle=de/16%2===0?"#111111":"#ffffff",W.fillRect(de,ne-16,16,8),W.fillStyle=de/16%2===1?"#111111":"#ffffff",W.fillRect(de,ne-8,16,8);W.fillStyle="#111111",W.beginPath(),W.arc(H*.42,24,15,0,Math.PI*2),W.fill(),W.font='900 20px "Helvetica Neue", Arial, sans-serif',W.fillStyle="#f5b800",W.textAlign="center",W.textBaseline="middle",W.fillText("T",H*.42,25),W.fillStyle="#111111",W.font='900 17px "Helvetica Neue", Arial, sans-serif',W.fillText("NYC TAXI",H*.67,25)}),f=In(128,64,(W,H,ne)=>{W.fillStyle="#f2b814",W.fillRect(0,0,H,ne),W.fillStyle="#0e2c6b",W.fillRect(0,0,H,14),W.font="900 10px Arial, sans-serif",W.fillStyle="#ffffff",W.textAlign="center",W.fillText("NEW YORK",H*.5,11),W.font="900 22px Menlo, monospace",W.fillStyle="#0e2c6b",W.fillText("T742819C",H*.5,44)}),m=new je({map:f}),_=new Le({color:16234752,roughness:.22,metalness:.35,envMapIntensity:1.55}),p=new Le({map:u,roughness:.26,metalness:.28,envMapIntensity:1.4}),g=In(128,64,(W,H,ne)=>{W.fillStyle="#ffe566",W.fillRect(0,0,H,ne),W.strokeStyle="#1a1a1a",W.lineWidth=4,W.strokeRect(3,3,H-6,ne-6),W.font='900 34px "Helvetica Neue", Arial, sans-serif',W.fillStyle="#111111",W.textAlign="center",W.textBaseline="middle",W.fillText("4Y82",H*.5,ne*.52)}),y=new je({map:g}),S=In(128,128,(W,H,ne)=>{let de=W.createRadialGradient(H*.5,ne*.85,4,H*.5,ne*.55,H*.52);de.addColorStop(0,"rgba(255, 245, 210, 0.45)"),de.addColorStop(.45,"rgba(255, 235, 185, 0.14)"),de.addColorStop(1,"rgba(255, 220, 160, 0.0)"),W.fillStyle=de,W.fillRect(0,0,H,ne)}),v=new je({map:S,transparent:!0,depthWrite:!1,blending:Xn,polygonOffset:!0,polygonOffsetFactor:-3}),w=In(128,128,(W,H,ne)=>{let de=W.createRadialGradient(H*.5,ne*.2,4,H*.5,ne*.45,H*.48);de.addColorStop(0,"rgba(255, 28, 20, 0.42)"),de.addColorStop(.5,"rgba(255, 16, 12, 0.12)"),de.addColorStop(1,"rgba(255, 0, 0, 0.0)"),W.fillStyle=de,W.fillRect(0,0,H,ne)}),T=new je({map:w,transparent:!0,depthWrite:!1,blending:Xn,polygonOffset:!0,polygonOffsetFactor:-3}),x=In(512,128,(W,H,ne)=>{W.fillStyle="#e4e9f0",W.fillRect(0,0,H,ne),W.fillStyle="#004ca8",W.fillRect(0,ne*.66,H,ne*.22),W.fillStyle="#20242c",W.fillRect(0,ne*.88,H,ne*.12);for(let de=0;de<8;de++){let ce=18+de*60,se=W.createLinearGradient(0,18,0,74);se.addColorStop(0,"#ffe8b8"),se.addColorStop(.65,"#8a7a5c"),se.addColorStop(1,"#1d222c"),W.fillStyle=se,W.fillRect(ce,18,50,56),W.strokeStyle="#11141a",W.lineWidth=4,W.strokeRect(ce,18,50,56)}W.font='900 18px "Helvetica Neue", Arial, sans-serif',W.fillStyle="#ffffff",W.fillText("MTA  New York City Bus",28,ne*.8)}),E=In(256,256,(W,H,ne)=>{W.fillStyle="#e4e9f0",W.fillRect(0,0,H,ne),W.fillStyle="#004ca8",W.fillRect(0,ne*.66,H,ne*.2),W.fillStyle="#0c0d10",W.fillRect(H*.26,22,H*.48,38),W.font="900 28px Menlo, monospace",W.fillStyle="#ffaa11",W.textAlign="center",W.fillText("M7  NYC",H*.5,50),W.fillStyle="#1c2028",W.fillRect(28,128,H-56,36),W.fillStyle="#363c48";for(let de=134;de<160;de+=6)W.fillRect(34,de,H-68,2);W.fillStyle="#1a3668",W.fillRect(28,72,H-56,48),W.font='800 15px "Helvetica Neue", Arial, sans-serif',W.fillStyle="#ffffff",W.fillText("NEW YORK CITY TRANSIT",H*.5,102),W.fillStyle="#1c2028",W.fillRect(0,ne*.88,H,ne*.12)}),I=new Le({map:x,emissive:16770218,emissiveMap:x,emissiveIntensity:.28,roughness:.34,metalness:.2}),R=new Le({map:E,emissive:16777215,emissiveMap:E,emissiveIntensity:.25,roughness:.36,metalness:.2}),L=new Le({color:15133424,roughness:.32,metalness:.22}),D=In(256,64,(W,H,ne)=>{W.fillStyle="#09090b",W.fillRect(0,0,H,ne),W.font="900 32px Menlo, monospace",W.fillStyle="#ffaa11",W.textAlign="center",W.textBaseline="middle",W.fillText("M7  MIDTOWN",H*.5,ne*.52)}),U=new je({map:D}),B=In(256,64,(W,H,ne)=>{W.fillStyle="#eef2f8",W.fillRect(0,0,H,ne),W.fillStyle="#0a44a8",W.fillRect(0,20,H,20),W.font='900 18px "Helvetica Neue", Arial, sans-serif',W.fillStyle="#ffffff",W.textAlign="center",W.fillText("N Y P D   POLICE",H*.5,36)}),V=new Le({map:B,roughness:.28,metalness:.25}),J=new je({color:new ie(3.4,.16,.16)}),G=new je({color:new ie(.18,.65,3.8)}),z=new Le({color:1250846,roughness:.16,metalness:.72,envMapIntensity:1.8}),q=new Le({color:15396597,roughness:.34,metalness:.2}),Q=new Le({color:9081502,roughness:.22,metalness:.65,envMapIntensity:1.5}),k=new Pt(3.4,6.2);k.rotateX(-Math.PI*.5);let he=new Pt(2.6,3);return he.rotateX(-Math.PI*.5),bl={wheelGeo:i,rimGeo:e,headBeamGeo:k,tailBeamGeo:he,tireMat:t,rimMat:n,glassMat:s,clearGlassMat:r,darkTrimMat:a,chromeMat:o,headlightMat:l,tailDimMat:c,tailBrakeMat:h,amberMat:d,taxiMat:_,taxiDoorMat:p,medallionMat:y,plateMat:m,headBeamMat:v,tailBeamMat:T,mtaSideMat:I,mtaRearMat:R,mtaBodyMat:L,mtaDestMat:U,nypdDoorMat:V,nypdRedMat:J,nypdBlueLightMat:G,blackCarMat:z,silverCarMat:Q,whiteMat:q},bl}function lh(i=!1){let e=P0(),t=new Mt,n=new Mt;t.add(n),n.add(St(1.88,.5,4.66,e.taxiMat,0,.54,0));let s=St(1.8,.2,1.52,e.taxiMat,0,.84,1.46);s.rotation.x=.055,n.add(s),n.add(St(1.8,.24,1.08,e.taxiMat,0,.87,-1.72));let r=[e.taxiDoorMat,e.taxiDoorMat,e.darkTrimMat,e.darkTrimMat,e.taxiMat,e.taxiMat],a=new be(oh(1.9,.36,2.28),r);if(a.position.set(0,.62,-.05),n.add(a),n.add(St(1.56,.09,1.92,e.taxiMat,0,1.49,-.22)),i){n.add(St(.56,.52,.16,e.darkTrimMat,.36,.94,-.25)),n.add(St(.56,.52,.16,e.darkTrimMat,-.36,.94,-.25)),n.add(St(.24,.18,.12,e.darkTrimMat,.36,1.24,-.26)),n.add(St(.24,.18,.12,e.darkTrimMat,-.36,1.24,-.26)),n.add(St(1.46,.44,.22,e.darkTrimMat,0,.92,-.96));for(let g of[-.76,.76]){let y=St(.07,.62,.08,e.taxiMat,g,1.2,.86);y.rotation.x=-.44,n.add(y),n.add(St(.07,.58,.09,e.darkTrimMat,g,1.2,-.18));let S=St(.09,.62,.14,e.taxiMat,g,1.2,-1.24);S.rotation.x=.44,n.add(S)}let _=St(1.5,.58,.03,e.clearGlassMat,0,1.2,.88);_.rotation.x=-.44,n.add(_);let p=St(1.5,.54,.03,e.clearGlassMat,0,1.2,-1.25);p.rotation.x=.44,n.add(p)}else{n.add(St(1.62,.56,2.04,e.glassMat,0,1.18,-.2));let _=St(1.58,.56,.08,e.glassMat,0,1.18,.9);_.rotation.x=-.45,n.add(_);let p=St(1.56,.54,.08,e.glassMat,0,1.18,-1.26);p.rotation.x=.45,n.add(p)}n.add(St(.76,.24,.3,e.medallionMat,0,1.66,.02)),n.add(St(.8,.05,.34,e.darkTrimMat,0,1.55,.02)),n.add(St(1.92,.24,.22,e.darkTrimMat,0,.34,2.3)),n.add(St(1.92,.26,.22,e.darkTrimMat,0,.35,-2.3)),n.add(St(.96,.24,.08,e.chromeMat,0,.62,2.34)),n.add(St(.92,.06,.06,e.chromeMat,0,.86,-2.29)),n.add(St(.38,.19,.04,e.plateMat,0,.62,-2.33)),n.add(St(.18,.11,.13,e.taxiMat,-1,1,.62)),n.add(St(.18,.11,.13,e.taxiMat,1,1,.62)),n.add(St(.38,.15,.08,e.headlightMat,-.66,.66,2.33)),n.add(St(.38,.15,.08,e.headlightMat,.66,.66,2.33)),n.add(St(.12,.12,.08,e.amberMat,-.88,.65,2.28)),n.add(St(.12,.12,.08,e.amberMat,.88,.65,2.28));let o=St(.42,.16,.08,e.tailDimMat,-.66,.74,-2.32),l=St(.42,.16,.08,e.tailDimMat,.66,.74,-2.32),c=St(.46,.055,.06,e.tailDimMat,0,1.4,-1.24);n.add(o,l,c);let h=new be(e.headBeamGeo,e.headBeamMat);h.position.set(0,.035,5.2),t.add(h);let d=new be(e.tailBeamGeo,e.tailBeamMat);d.position.set(0,.035,-3.5),t.add(d);let u=[],f=[];for(let[_,p,g,y]of[[-.9,.34,1.42,!0],[.9,.34,1.42,!0],[-.9,.34,-1.42,!1],[.9,.34,-1.42,!1]]){let S=new Mt;S.position.set(_,p,g);let v=new Mt;v.add(new be(e.wheelGeo,e.tireMat)),v.add(new be(e.rimGeo,e.rimMat)),S.add(v),t.add(S),u.push(v),y&&f.push(S)}let m=null;if(i){n.add(St(1.5,.24,.42,e.darkTrimMat,0,.9,.72));let _=In(256,64,(v,w,T)=>{v.fillStyle="#070a10",v.fillRect(0,0,w,T),v.strokeStyle="#00d8ff",v.lineWidth=4,v.beginPath(),v.arc(72,34,22,.7,Math.PI*1.9),v.stroke(),v.strokeStyle="#ffbb22",v.beginPath(),v.arc(178,34,22,.7,Math.PI*1.9),v.stroke(),v.font="800 13px Menlo, monospace",v.fillStyle="#66ffcc",v.fillText("MPH",58,42),v.fillText("RPM",164,42)});n.add(St(.46,.14,.04,new je({map:_}),.36,1,.64));let p=new Mt;p.position.set(.36,1.02,.48),p.rotation.x=-.35,p.add(new be(new Rn(.16,.02,8,18),e.darkTrimMat)),p.add(St(.28,.03,.025,e.chromeMat,0,0,0)),n.add(p),m=p;let g=In(128,64,(v,w,T)=>{v.fillStyle="#070a0d",v.fillRect(0,0,w,T),v.font="800 15px Menlo, monospace",v.fillStyle="#00ff88",v.fillText("NYC RATE 1",10,22),v.font="900 22px Menlo, monospace",v.fillStyle="#ff4433",v.fillText("HIRED",20,48)}),y=new je({map:g}),S=new be(oh(.24,.11,.06),[e.darkTrimMat,e.darkTrimMat,e.darkTrimMat,e.darkTrimMat,e.darkTrimMat,y]);S.position.set(-.04,1.01,.64),n.add(S)}return{root:t,bodyGroup:n,wheels:u,frontPivots:f,steeringWheel:m,setBraking(_){let p=_?e.tailBrakeMat:e.tailDimMat;o.material=p,l.material=p,c.material=p}}}function St(i,e,t,n,s,r,a){let o=new be(oh(i,e,t),n);return o.position.set(s,r,a),o}function Xm(i,e,t,n){let s=[],r=(a,o)=>{if(a.length===0)return;let l=new Rt(Wm(a),o,n);l.frustumCulled=!1,i.add(l),s.push(l)};if(t==="taxi")r([ft(1.88,.5,4.66,0,.54,0),ft(1.8,.2,1.52,0,.84,1.46,.055),ft(1.8,.24,1.08,0,.87,-1.72),ft(1.56,.09,1.92,0,1.49,-.22),ft(.18,.11,.13,-1,1,.62),ft(.18,.11,.13,1,1,.62)],e.taxiMat),r([ft(1.62,.56,2.04,0,1.18,-.2),ft(1.58,.56,.08,0,1.18,.9,-.45),ft(1.56,.54,.08,0,1.18,-1.26,.45),ft(1.92,.24,.22,0,.34,2.3),ft(1.92,.26,.22,0,.35,-2.3)],e.glassMat),r([ft(1.9,.36,2.28,0,.62,-.05)],e.taxiDoorMat),r([ft(.76,.24,.3,0,1.66,.02)],e.medallionMat),r([ft(.38,.15,.08,-.66,.66,2.33),ft(.38,.15,.08,.66,.66,2.33)],e.headlightMat),r([ft(.38,.19,.04,0,.62,-2.33)],e.plateMat);else if(t==="bus"){let a=[e.mtaSideMat,e.mtaSideMat,e.mtaBodyMat,e.darkTrimMat,e.mtaBodyMat,e.mtaRearMat],o=new Ge(2.48,2.55,11.4);o.translate(0,1.72,0);let l=new Rt(o,a,n);l.frustumCulled=!1,i.add(l),s.push(l),r([ft(2.24,1.15,.1,0,1.95,5.71),ft(1.85,.28,5.5,0,3.12,-.6)],e.glassMat),r([ft(1.65,.34,.12,0,2.75,5.72)],e.mtaDestMat),r([ft(.38,.22,.08,-.88,.85,5.72),ft(.38,.22,.08,.88,.85,5.72)],e.headlightMat)}else t==="suv"?(r([ft(1.98,.62,5.05,0,.62,0),ft(1.7,.1,2.75,0,1.56,-.22)],e.blackCarMat),r([ft(1.76,.6,2.95,0,1.22,-.22),ft(1.98,.22,.18,0,.36,-2.54)],e.glassMat),r([ft(.38,.16,.08,-.7,.74,2.54),ft(.38,.16,.08,.7,.74,2.54)],e.headlightMat)):t==="nypd"?(r([ft(1.98,.62,4.75,0,.62,0),ft(1.7,.1,1.98,0,1.56,-.22)],e.whiteMat),r([ft(2,.36,2.4,0,.65,-.05)],e.nypdDoorMat),r([ft(1.76,.6,2.15,0,1.22,-.22)],e.glassMat),r([ft(.5,.14,.22,-.28,1.68,-.1)],e.nypdRedMat),r([ft(.5,.14,.22,.28,1.68,-.1)],e.nypdBlueLightMat),r([ft(.38,.16,.08,-.7,.74,2.39),ft(.38,.16,.08,.7,.74,2.39)],e.headlightMat)):(r([ft(2.25,2.25,4.4,0,1.85,-.95)],e.whiteMat),r([ft(2.05,1.35,1.95,0,1.22,2.22)],e.silverCarMat),r([ft(1.85,.65,.08,0,1.58,3.21)],e.glassMat),r([ft(.34,.18,.08,-.75,.78,3.21),ft(.34,.18,.08,.75,.78,3.21)],e.headlightMat));return s}var El=class{constructor(e,t){this.scene=e,this.signals=t,this.group=new Mt,this.group.name="NYCTraffic",this.vehicles=[],this.parkedCabs=[],this.honkCooldown=0,this.onHonk=null,this.dummy=new Ct,this.wDummy=new Ct,this._initTraffic(),this._spawnIconicStationaryUnits(),e.add(this.group)}_pickType(e=!0){let t=Math.random();return t<.54?"taxi":t<.78?"suv":e&&t<.88?"bus":t<.94?"nypd":"truck"}_initTraffic(){let e=P0(),t=It.avenues["7th"],n=It.crossStreets.map(h=>h.z),s=[t.x-5.6,t.x-1.9,t.x+1.9,t.x+5.6];for(let h=0;h<s.length;h++){let d=s[h],u=8;for(let f=0;f<u;f++){let m=this._pickType(h===0||h===3),_=-280+f*(560/u)+(Math.random()-.5)*18;this.vehicles.push({type:m,length:m==="bus"?11.8:m==="truck"?6.8:m==="suv"?5.2:4.8,axis:"z",dir:1,yaw:0,laneKey:`7th_${h}`,laneCoord:d,pos:_,minBound:-310,maxBound:315,speed:7.5+Math.random()*4,maxSpeed:m==="bus"?9.2:11.5+Math.random()*3.5,stopPoints:n.map(p=>p-9.2),braking:!1,wheelRot:Math.random()*6,hidden:!1})}}let r=[{z:213.5-4.4,dir:-1,num:42,count:6,allowBus:!0},{z:213.5+4.4,dir:1,num:42,count:6,allowBus:!0},{z:128.1,dir:-1,num:43,count:4,allowBus:!1},{z:48.4,dir:1,num:44,count:4,allowBus:!1},{z:-31.4,dir:-1,num:45,count:4,allowBus:!1},{z:-111.5,dir:1,num:46,count:4,allowBus:!1},{z:-191.1,dir:-1,num:47,count:4,allowBus:!1},{z:-269.6,dir:1,num:48,count:3,allowBus:!1}],a=h=>h>0?[It.avenues["8th"].x-11.5,t.x-11.5,It.avenues["6th"].x-11.5]:[It.avenues["8th"].x+11.5,t.x+11.5,It.avenues["6th"].x+11.5];for(let h of r)for(let d=0;d<h.count;d++){let u=this._pickType(h.allowBus),f=-260+d*(520/h.count)+(Math.random()-.5)*24;this.vehicles.push({type:u,length:u==="bus"?11.8:u==="truck"?6.8:u==="suv"?5.2:4.8,axis:"x",dir:h.dir,yaw:h.dir>0?Math.PI*.5:-Math.PI*.5,laneKey:`st_${h.num}_${h.dir}`,laneCoord:h.z,pos:f,minBound:-285,maxBound:285,speed:7+Math.random()*3.5,maxSpeed:u==="bus"?8.8:10.5+Math.random()*3,stopPoints:a(h.dir),streetZ:h.z,braking:!1,wheelRot:Math.random()*6,hidden:!1})}this.archetypes={};for(let h of["taxi","bus","suv","nypd","truck"]){let d=this.vehicles.filter(u=>u.type===h);d.forEach((u,f)=>{u.archIdx=f}),d.length>0&&(this.archetypes[h]={list:d,meshes:Xm(this.group,e,h,d.length)})}let o=this.vehicles.length;this.tireInst=new Rt(e.wheelGeo,e.tireMat,o*4),this.tireInst.frustumCulled=!1,this.group.add(this.tireInst);let l=new Ge(.42,.18,.08),c=new je({color:16777215});this.brakeInst=new Rt(l,c,o*2),this.brakeInst.frustumCulled=!1,this.group.add(this.brakeInst),this.beamInst=new Rt(e.headBeamGeo,e.headBeamMat,o),this.beamInst.frustumCulled=!1,this.group.add(this.beamInst),this.colBrakeOn=new ie(3.8,.14,.09),this.colBrakeDim=new ie(1.3,.08,.06)}_spawnIconicStationaryUnits(){let e=[{x:9.2,z:-134,ry:0,label:"46th & 7th Ave (Duffy Square)"},{x:9.2,z:-58,ry:0,label:"45th & 7th Ave (Marriott / 1540 Bway)"},{x:9.2,z:86,ry:0,label:"43rd & 7th Ave (Paramount / One TS)"}];for(let t of e){let n=lh(!1);n.root.position.set(t.x,0,t.z),n.root.rotation.y=t.ry,this.group.add(n.root),this.parkedCabs.push({mesh:n,x:t.x,z:t.z,ry:t.ry,label:t.label,taken:!1})}}findNearestEnterableCab(e,t,n=7){let s=null,r=n;for(let a of this.parkedCabs){if(a.taken)continue;let o=Math.hypot(a.x-e,a.z-t);o<r&&(r=o,s={source:"parked",obj:a,x:a.x,z:a.z,ry:a.ry,dist:o})}for(let a of this.vehicles){if(a.type!=="taxi"||a.hidden)continue;let o=a.axis==="z"?a.laneCoord:a.pos,l=a.axis==="z"?a.pos:a.laneCoord,c=Math.hypot(o-e,l-t);c<r&&a.speed<8.5&&(r=c,s={source:"traffic",obj:a,x:o,z:l,ry:a.yaw,dist:c})}return s}update(e,t,n,s){this.honkCooldown>0&&(this.honkCooldown-=e);let r={};for(let l of this.vehicles)l.hidden||(r[l.laneKey]||=[]).push(l);let a=this.dummy,o=this.wDummy;for(let l=0;l<this.vehicles.length;l++){let c=this.vehicles[l];if(c.hidden){a.position.set(0,-50,0),a.scale.setScalar(.001),a.updateMatrix();let k=this.archetypes[c.type];if(k)for(let he of k.meshes)he.setMatrixAt(c.archIdx,a.matrix);this.beamInst.setMatrixAt(l,a.matrix);for(let he=0;he<4;he++)this.tireInst.setMatrixAt(l*4+he,a.matrix);for(let he=0;he<2;he++)this.brakeInst.setMatrixAt(l*2+he,a.matrix);continue}let h=c.maxSpeed,d=!1;for(let k of c.stopPoints){let he=(k-c.pos)*c.dir;if(he>.5&&he<24){let W=c.axis==="z"?k+9.2*c.dir:c.streetZ,H=this.signals.getPhase(W),ne=c.axis==="z"?H.ave:H.cross;(ne==="red"||ne==="yellow"&&he>6.5)&&(he<c.length*.5+1.8?h=0:h=Math.min(h,(he-c.length*.5)*.72));break}}let u=r[c.laneKey];for(let k of u){if(k===c)continue;let he=(k.pos-c.pos)*c.dir-(c.length*.5+k.length*.5);he>-1&&he<18&&(he<2.4?h=0:h=Math.min(h,Math.max(0,(he-2)*.75)))}let f=c.axis==="z"?c.laneCoord:c.pos,m=c.axis==="z"?c.pos:c.laneCoord,_=[t];s&&n&&_.push(n);for(let k of _){if(!k)continue;let he=k.x-f,W=k.z-m,H=c.axis==="z"?W*c.dir:he*c.dir,ne=Math.abs(c.axis==="z"?he:W),de=s?2.6:1.7,ce=c.length*.5+(s?5.2:3.2);ne<de&&H>.5&&H<ce+9&&(H<ce?(h=0,d=!0):h=Math.min(h,(H-ce)*.9))}d&&this.honkCooldown<=0&&Math.hypot(f-t.x,m-t.z)<22&&(this.honkCooldown=2.8+Math.random()*2.5,this.onHonk&&this.onHonk(f,m));let p=c.speed,g=h<c.speed?14:5.2;c.speed+=Math.sign(h-c.speed)*Math.min(Math.abs(h-c.speed),g*e),c.braking=c.speed<p-.05||c.speed<.4&&h<.2,c.pos+=c.speed*c.dir*e,c.dir>0&&c.pos>c.maxBound&&(c.pos=c.minBound),c.dir<0&&c.pos<c.minBound&&(c.pos=c.maxBound);let y=c.axis==="z"?c.laneCoord:c.pos,S=c.axis==="z"?c.pos:c.laneCoord;c.wheelRot+=c.speed*e/(c.type==="bus"?.48:.34),a.position.set(y,0,S),a.rotation.set(0,c.yaw,0),a.scale.set(1,1,1),a.updateMatrix();let v=this.archetypes[c.type];if(v)for(let k of v.meshes)k.setMatrixAt(c.archIdx,a.matrix);let w=Math.sin(c.yaw),T=Math.cos(c.yaw),x=Math.cos(c.yaw),E=-Math.sin(c.yaw),I=c.length*.5+2.8;o.position.set(y+w*I,.035,S+T*I),o.rotation.set(0,c.yaw,0),o.scale.set(c.type==="bus"?1.25:1,1,1),o.updateMatrix(),this.beamInst.setMatrixAt(l,o.matrix);let R=c.type==="bus",L=R?1.18:.92,D=R?3.6:c.type==="truck"?2:1.44,U=R?-3.4:c.type==="truck"?-1.8:-1.44,B=R?.48:.34,V=R?1.38:1,J=[[-L,D],[L,D],[-L,U],[L,U]];for(let k=0;k<4;k++){let[he,W]=J[k];o.position.set(y+x*he+w*W,B,S+E*he+T*W),o.rotation.order="YXZ",o.rotation.set(c.wheelRot,c.yaw,0),o.scale.setScalar(V),o.updateMatrix(),this.tireInst.setMatrixAt(l*4+k,o.matrix)}let G=-c.length*.5+.04,z=R?1:.68,q=R?1.05:.76,Q=c.braking?this.colBrakeOn:this.colBrakeDim;for(let k=0;k<2;k++){let he=k===0?-z:z;o.position.set(y+x*he+w*G,q,S+E*he+T*G),o.rotation.set(0,c.yaw,0),o.scale.set(1,R?2.1:1,1),o.updateMatrix(),this.brakeInst.setMatrixAt(l*2+k,o.matrix),this.brakeInst.setColorAt(l*2+k,Q)}}for(let l in this.archetypes)for(let c of this.archetypes[l].meshes)c.instanceMatrix.needsUpdate=!0;this.tireInst.instanceMatrix.needsUpdate=!0,this.brakeInst.instanceMatrix.needsUpdate=!0,this.brakeInst.instanceColor&&(this.brakeInst.instanceColor.needsUpdate=!0),this.beamInst.instanceMatrix.needsUpdate=!0}};function Ym(){let i=[],e=(h,d,u,f,m,_,p,g,y=1,S=1,v=1)=>{let w=h.index?h.toNonIndexed():h;(y!==1||S!==1||v!==1)&&w.scale(y,S,v),w.translate(d,u,f);let T=w.attributes.position.count,x=new Float32Array(T).fill(m),E=new Float32Array(T*3);for(let I=0;I<T;I++)E[I*3]=_,E[I*3+1]=p,E[I*3+2]=g;w.setAttribute("aPart",new ot(x,1)),w.setAttribute("aPivot",new ot(E,3)),i.push(w)};e(new Ke(.19,.22,.64,8),0,1.1,0,0,0,1.1,0,1.05,1,.68),e(new Nt(.2,8,5),0,1.38,0,0,0,1.38,0,1.24,.48,.68);let t=new Rn(.102,.036,5,10);t.rotateX(Math.PI*.5),e(t,0,1.44,0,10,0,1.44,0,1,1,1),e(new Ke(.055,.062,.09,7),0,1.48,0,1,0,1.48,0),e(new Nt(.112,8,6),0,1.61,.01,1,0,1.61,0,.92,1.08,.98),e(new Nt(.118,8,5,0,Math.PI*2,0,Math.PI*.56),0,1.63,-.008,2,0,1.63,0,.96,1.04,1.02),e(new Nt(.062,6,5),-.24,1.36,0,3,-.24,1.36,0),e(new Ke(.056,.044,.52,6),-.24,1.11,0,3,-.24,1.36,0),e(new Nt(.046,6,5),-.24,.85,0,1,-.24,1.36,0),e(new Nt(.062,6,5),.24,1.36,0,4,.24,1.36,0),e(new Ke(.056,.044,.52,6),.24,1.11,0,4,.24,1.36,0),e(new Nt(.046,6,5),.24,.85,0,4,.24,1.36,0),e(new Ge(.072,.13,.018),.24,.82,.08,7,.24,1.36,0),e(new Ke(.076,.062,.4,6),-.105,.64,0,5,-.105,.84,0),e(new Ke(.06,.046,.4,6),-.105,.26,0,8,-.105,.84,0),e(new Nt(.06,6,5),-.105,.045,.045,8,-.105,.84,0,1,.72,1.75),e(new Ke(.076,.062,.4,6),.105,.64,0,6,.105,.84,0),e(new Ke(.06,.046,.4,6),.105,.26,0,9,.105,.84,0),e(new Nt(.06,6,5),.105,.045,.045,9,.105,.84,0,1,.72,1.75);let n=0;for(let h of i)n+=h.attributes.position.count;let s=new Float32Array(n*3),r=new Float32Array(n*3),a=new Float32Array(n),o=new Float32Array(n*3),l=0;for(let h of i){let d=h.attributes.position.count;s.set(h.attributes.position.array,l*3),r.set(h.attributes.normal.array,l*3),a.set(h.attributes.aPart.array,l),o.set(h.attributes.aPivot.array,l*3),l+=d,h.dispose()}let c=new bt;return c.setAttribute("position",new ot(s,3)),c.setAttribute("normal",new ot(r,3)),c.setAttribute("aPart",new ot(a,1)),c.setAttribute("aPivot",new ot(o,3)),c}var I0=[1711396,2370620,8149562,3877414,9379116,1916725,4540754,12092472,2504792,13159636,6038592,3033646,13908008,1974827,7037010],L0=[1382432,2041912,2828582,3882308,4865842],N0=[15253664,13934974,12090968,9262904,6043170,15781296],Tl=class{constructor(e,t){this.scene=e,this.signals=t,this.count=430,this.agents=[];let n=Ym();this.animData=new Float32Array(this.count*4);let s=new Float32Array(this.count*3),r=new Float32Array(this.count*3),a=new Float32Array(this.count*3),o=new ie;for(let c=0;c<this.count;c++)o.setHex(I0[c%I0.length]),s.set([o.r,o.g,o.b],c*3),o.setHex(L0[c*7%L0.length]),r.set([o.r,o.g,o.b],c*3),o.setHex(N0[c*11%N0.length]),a.set([o.r,o.g,o.b],c*3);this.animAttr=new Wn(this.animData,4),this.animAttr.setUsage(Dc),n.setAttribute("aAnim",this.animAttr),n.setAttribute("aCoat",new Wn(s,3)),n.setAttribute("aPants",new Wn(r,3)),n.setAttribute("aSkin",new Wn(a,3));let l=new Le({color:16777215,roughness:.78,metalness:.05});l.onBeforeCompile=c=>{c.vertexShader=c.vertexShader.replace("#include <common>",`#include <common>
           attribute float aPart;
           attribute vec3 aPivot;
           attribute vec4 aAnim;
           attribute vec3 aCoat;
           attribute vec3 aPants;
           attribute vec3 aSkin;
           varying vec3 vPartColor;
           varying float vPhoneGlow;

           vec3 rotXAround(vec3 p, vec3 piv, float a) {
             vec3 d = p - piv;
             float c = cos(a), s = sin(a);
             return piv + vec3(d.x, d.y * c - d.z * s, d.y * s + d.z * c);
           }`).replace("#include <begin_vertex>",`#include <begin_vertex>
           float phase = aAnim.x;
           float amp = aAnim.y;
           float sit = aAnim.z;
           float phone = aAnim.w;

           float legSwing = sin(phase) * 0.56 * amp;
           float armSwing = sin(phase) * 0.44 * amp;
           float bob = abs(sin(phase)) * 0.042 * amp;

           vPhoneGlow = 0.0;

           if (aPart > 4.5 && aPart < 6.5) {
             // Left (5) / Right (6) Thigh
             float dir = aPart < 5.5 ? 1.0 : -1.0;
             float angle = mix(legSwing * dir, -1.48, sit);
             transformed = rotXAround(transformed, aPivot, angle);
             vPartColor = aPants;
           } else if (aPart > 7.5 && aPart < 9.5) {
             // Left (8) / Right (9) Shin + Shoe: swings with leg when walking, bends 90 deg DOWN at knee when sitting!
             float dir = aPart < 8.5 ? 1.0 : -1.0;
             if (sit > 0.5) {
               // First follow thigh to knee, then drop shin straight down onto lower TKTS step!
               vec3 kneePivot = vec3(aPivot.x, 0.46, 0.0);
               transformed = rotXAround(transformed, kneePivot, 1.48); // pre-bend knee so after hip rot it hangs down
               transformed = rotXAround(transformed, aPivot, -1.48);
             } else {
               transformed = rotXAround(transformed, aPivot, legSwing * dir);
             }
             vPartColor = aPants * 0.92;
           } else if (aPart > 2.5 && aPart < 4.5) {
             // Left (3) / Right (4) Arm
             float dir = aPart < 3.5 ? -1.0 : 1.0;
             float angle = armSwing * dir;
             if (aPart > 3.5 && phone > 0.5) {
               angle = -1.28;
             } else if (sit > 0.5) {
               angle = -0.45;
             }
             transformed = rotXAround(transformed, aPivot, angle);
             vPartColor = aCoat;
           } else if (aPart > 6.5 && aPart < 7.5) {
             // Smartphone mesh
             if (phone > 0.5) {
               transformed = rotXAround(transformed, aPivot, -1.28);
               vPartColor = vec3(0.75, 0.92, 1.0);
               vPhoneGlow = 2.0;
             } else {
               transformed = vec3(0.0);
               vPartColor = vec3(0.0);
             }
           } else if (aPart > 9.5) {
             // Scarf / collar accent
             vPartColor = mix(aCoat, vec3(0.82, 0.24, 0.28), 0.45);
           } else if (aPart > 0.5 && aPart < 1.5) {
             vPartColor = aSkin;
           } else if (aPart > 1.5 && aPart < 2.5) {
             vPartColor = aPants * 0.55; // hair / knit beanie
           } else {
             vPartColor = aCoat;
           }

           // Subtle walk bob or seated pelvic drop onto TKTS step!
           transformed.y += bob - sit * 0.44;`),c.fragmentShader=c.fragmentShader.replace("#include <common>",`#include <common>
           varying vec3 vPartColor;
           varying float vPhoneGlow;`).replace("#include <color_fragment>",`#include <color_fragment>
           diffuseColor.rgb *= vPartColor;`).replace("#include <emissivemap_fragment>",`#include <emissivemap_fragment>
           if (vPhoneGlow > 0.1) {
             totalEmissiveRadiance += vec3(0.55, 0.85, 1.2) * vPhoneGlow;
           }`)},this.mesh=new Rt(n,l,this.count),this.mesh.castShadow=!1,this.mesh.receiveShadow=!0,this.mesh.frustumCulled=!1,e.add(this.mesh),this.dummy=new Ct,this._spawnCrowds()}_spawnCrowds(){let e=0;for(let s=0;s<68&&e<this.count;s++,e++){let r=.08+Math.random()*.78,a=-162.15-r*15.2,o=-20.69+r*(-25.22- -20.69)+.7,l=-10.25+r*(-10.46- -10.25)-.7,c=o+Math.random()*(l-o),h=Ls(c,a)??.5;this.agents.push({mode:"sit_tkts",x:c,y:h,z:a,yaw:(Math.random()-.5)*.55,scale:.92+Math.random()*.14,phase:Math.random()*6.28,speed:0,phone:Math.random()<.35?1:0})}let t=[{x0:-32,x1:-8,z0:-156,z1:-120,weight:58},{x0:-20,x1:-7.5,z0:-102,z1:-41,weight:52},{x0:13,x1:24,z0:-22,z1:39,weight:32},{x0:13.5,x1:30,z0:56,z1:96,weight:32},{x0:25,x1:46,z0:136,z1:198,weight:36}];for(let s of t)for(let r=0;r<s.weight&&e<this.count;r++,e++){let a=s.x0+Math.random()*(s.x1-s.x0),o=s.z0+Math.random()*(s.z1-s.z0),l=s.x0+Math.random()*(s.x1-s.x0),c=s.z0+Math.random()*(s.z1-s.z0);this.agents.push({mode:"plaza",bounds:s,x:a,y:.17,z:o,tx:l,tz:c,yaw:Math.atan2(l-a,c-o),scale:.9+Math.random()*.17,phase:Math.random()*6.28,baseSpeed:1.15+Math.random()*.85,speed:1.3,pauseTimer:Math.random()<.25?2+Math.random()*6:0,phone:Math.random()<.3?1:0})}let n=[213.5,128.1,48.4,-31.4,-111.5,-191.1];for(;e<this.count;){if(e%3===0){let r=n[e%n.length],a=(e%2===0?-1:1)*(r===213.5?11.2:7.5),o=r+a+(Math.random()-.5)*1.4,l=Math.random()<.5?1:-1,c=l>0?-12-Math.random()*14:18+Math.random()*14;this.agents.push({mode:"crosswalk_ew",streetZ:r,x:c,y:.16,z:o,dir:l,yaw:l>0?Math.PI*.5:-Math.PI*.5,scale:.91+Math.random()*.16,phase:Math.random()*6.28,baseSpeed:1.45+Math.random()*.65,speed:1.5,phone:0})}else{let r=(e%2===0?13.8:-9)+(Math.random()-.5)*2.2,a=-195+Math.random()*410,o=Math.random()<.5?1:-1;this.agents.push({mode:"sidewalk_ns",laneX:r,x:r,y:.16,z:a,dir:o,yaw:o>0?0:Math.PI,scale:.91+Math.random()*.17,phase:Math.random()*6.28,baseSpeed:1.45+Math.random()*.75,speed:1.6,phone:Math.random()<.12?1:0})}e++}}update(e,t,n,s,r){let a=It.avenues["7th"],o=a.x-a.width*.5,l=a.x+a.width*.5;for(let c=0;c<this.agents.length;c++){let h=this.agents[c],d=0,u=0,f=0;if(h.mode==="sit_tkts")u=1,f=h.phone&&Math.sin(e*.35+h.phase)>.2?1:0;else if(h.mode==="plaza"){if(h.pauseTimer>0)h.pauseTimer-=t,h.speed=0,f=h.phone,h.yaw+=Math.sin(e*.6+c)*.12*t;else{let _=h.tx-h.x,p=h.tz-h.z,g=Math.hypot(_,p);if(g<1.2)h.tx=h.bounds.x0+Math.random()*(h.bounds.x1-h.bounds.x0),h.tz=h.bounds.z0+Math.random()*(h.bounds.z1-h.bounds.z0),Math.random()<.38&&(h.pauseTimer=2+Math.random()*5);else{let y=Math.atan2(_,p);h.yaw=qm(h.yaw,y,Math.min(1,t*5)),h.speed=h.baseSpeed,h.x+=_/g*h.speed*t,h.z+=p/g*h.speed*t,d=.85,h.phase+=h.speed*t*4.4}}h.x>11.8&&h.x<18&&h.z>98&&h.z<112.5&&(h.x=18.5),Math.hypot(h.x+15.5,h.z+158.8)<2.4&&(h.z+=1.5*t)}else if(h.mode==="crosswalk_ew"){let _=this.signals.getPhase(h.streetZ),p=_.pedCrossAve==="walk"||_.pedCrossAve==="flash",g=h.dir>0&&h.x>o-2&&h.x<o-.1,y=h.dir<0&&h.x<l+2&&h.x>l+.1,S=h.x>=o-.1&&h.x<=l+.1;!p&&(g||y)?h.speed=0:(h.speed=S&&!p?h.baseSpeed*1.45:h.baseSpeed,h.x+=h.dir*h.speed*t,d=1,h.phase+=h.speed*t*4.6),h.y=S?.02:.16,h.x>28&&(h.dir=-1,h.yaw=-Math.PI*.5),h.x<-24&&(h.dir=1,h.yaw=Math.PI*.5)}else if(h.mode==="sidewalk_ns"){let _=!1,p=!1;for(let g of It.crossStreets){let y=g.width*.5,S=h.z-g.z;Math.abs(S)<y?p=!0:h.dir>0&&S>-y-1.8&&S<=-y?this.signals.getPhase(g.z).pedCrossStreet==="dont"&&(_=!0):h.dir<0&&S<y+1.8&&S>=y&&this.signals.getPhase(g.z).pedCrossStreet==="dont"&&(_=!0)}_?h.speed=0:(h.speed=h.baseSpeed,h.z+=h.dir*h.speed*t,d=1,h.phase+=h.speed*t*4.6),h.y=p?.02:.16,h.z>218&&(h.dir=-1,h.yaw=Math.PI),h.z<-200&&(h.dir=1,h.yaw=0)}if(h.mode!=="sit_tkts"){let _=r&&s?s:n;if(_){let p=h.x-_.x,g=h.z-_.z,y=Math.hypot(p,g),S=r?4.4:1.5;if(y<S&&y>.01){let v=(S-y)/S*(r?5.5:2.2)*t;h.x+=p/y*v,h.z+=g/y*v,d=1}}}this.dummy.position.set(h.x,h.y,h.z),this.dummy.rotation.set(0,h.yaw,0),this.dummy.scale.setScalar(h.scale),this.dummy.updateMatrix(),this.mesh.setMatrixAt(c,this.dummy.matrix);let m=c*4;this.animData[m]=h.phase,this.animData[m+1]=d,this.animData[m+2]=u,this.animData[m+3]=f}this.mesh.instanceMatrix.needsUpdate=!0,this.animAttr.needsUpdate=!0}};function qm(i,e,t){let n=(e-i+Math.PI)%(Math.PI*2)-Math.PI;return n<-Math.PI&&(n+=Math.PI*2),i+n*t}var $m=[[12.1,17.3,99,111.5],[14.3,23.6,136.4,151.6],[-17.1,-13.9,-160.3,-157.3],[-12.2,-9.8,-126,-123.4]];function Zm(i,e,t){let n=!1,s=t.length/2;for(let r=0,a=s-1;r<s;a=r++){let o=t[r*2],l=t[r*2+1],c=t[a*2],h=t[a*2+1];l>e!=h>e&&i<(c-o)*(e-l)/(h-l+1e-9)+o&&(n=!n)}return n}function Km(i,e,t,n,s,r){let a=s-t,o=r-n,l=a*a+o*o;if(l<1e-6)return[t,n];let c=Math.max(0,Math.min(1,((i-t)*a+(e-n)*o)/l));return[t+c*a,n+c*o]}function ch(i,e){i.x=Math.max(-282,Math.min(286,i.x)),i.z=Math.max(-280,Math.min(306,i.z));let t=!1;for(let n=0;n<ih.length;n++){let s=ih[n];if(i.x<s[0]-e||i.x>s[1]+e||i.z<s[2]-e||i.z>s[3]+e)continue;let r=s[4],a=r.length/2,o=Zm(i.x,i.z,r),l=1e12,c=i.x,h=i.z;for(let d=0;d<a;d++){let u=(d+1)%a,[f,m]=Km(i.x,i.z,r[d*2],r[d*2+1],r[u*2],r[u*2+1]),_=(i.x-f)**2+(i.z-m)**2;_<l&&(l=_,c=f,h=m)}if(o||l<e*e){let d=Math.sqrt(l),u,f;d>1e-4?(u=(i.x-c)/d,f=(i.z-h)/d,o&&(u=-u,f=-f)):(u=0,f=1),i.x=c+u*(e+.04),i.z=h+f*(e+.04),t=!0}}for(let[n,s,r,a]of $m){let o=Math.max(n,Math.min(s,i.x)),l=Math.max(r,Math.min(a,i.z)),c=i.x-o,h=i.z-l,d=c*c+h*h;if(d<e*e){if(d<1e-6){let u=Math.abs(i.x-n),f=Math.abs(s-i.x),m=Math.abs(i.z-r),_=Math.abs(a-i.z),p=Math.min(u,f,m,_);p===u?i.x=n-e:p===f?i.x=s+e:p===m?i.z=r-e:i.z=a+e}else{let u=Math.sqrt(d);i.x=o+c/u*e,i.z=l+h/u*e}t=!0}}return t}var hh=[{id:1,name:"Duffy Square & TKTS",pos:[-13.5,.17,-142],yaw:Math.PI*.94,pitch:.09,drive:!1},{id:2,name:"45th & Broadway",pos:[-10.5,.17,-64],yaw:Math.PI*.92,pitch:.11,drive:!1},{id:3,name:"One TS & Nasdaq",pos:[18.5,.17,94],yaw:Math.PI*.9,pitch:.18,drive:!1},{id:4,name:"Top of TKTS Steps",pos:[-17.5,4.9,-178.5],yaw:Math.PI*.95,pitch:.04,drive:!1},{id:5,name:"42nd & 7th Crossroads",pos:[-3.5,.17,206],yaw:-.22,pitch:.14,drive:!1},{id:6,name:"Drive Yellow Cab (7th Ave)",pos:[4.6,0,-176],yaw:0,pitch:.04,drive:!0}],wl=class{constructor(e,t,n,s,r){this.scene=e,this.camera=t,this.dom=n,this.traffic=s,this.audio=r,this.pos=new O(-13.5,.17,-142),this.velY=0,this.onGround=!0,this.eyeHeight=1.68,this.yaw=Math.PI*.94,this.pitch=.09,this.bobPhase=0,this.stepAccum=0,this.isDriving=!1,this.cabCameraMode="chase",this.cab=lh(!0),this.cab.root.visible=!1,this.scene.add(this.cab.root),this.cabPos=new O(4.6,0,-176),this.cabYaw=0,this.cabSpeed=0,this.cabSteer=0,this.cabPitch=0,this.cabRoll=0,this.fareMeters=0,this.activeSourceCab=null,this.chaseCamPos=new O,this.chaseCamLook=new O,this.keys={},this.dragging=!1,this.lastMouse={x:0,y:0},this.pointerLocked=!1,this.nearCabPrompt=null,this.lastSpeedMph=0,this._bindInputs(),this._applyCamera(.016)}_bindInputs(){window.addEventListener("keydown",e=>{e.repeat&&["KeyE","KeyF","KeyC","KeyG","KeyH"].includes(e.code)||(this.keys[e.code]=!0,e.code==="KeyE"||e.code==="KeyF"?this.toggleEnterExitCab():e.code==="KeyG"?this.isDriving||this.summonAndEnterCab():e.code==="KeyC"&&this.isDriving?this.cabCameraMode=this.cabCameraMode==="chase"?"cockpit":"chase":e.code==="KeyH"&&this.isDriving&&this.audio&&this.audio.playHorn(!0))}),window.addEventListener("keyup",e=>{this.keys[e.code]=!1}),this.dom.addEventListener("mousedown",e=>{e.button===0&&(this.audio&&this.audio.unlock(),this.dragging=!0,this.lastMouse.x=e.clientX,this.lastMouse.y=e.clientY)}),this.dom.addEventListener("dblclick",()=>{document.pointerLockElement!==this.dom&&this.dom.requestPointerLock&&this.dom.requestPointerLock()}),window.addEventListener("mouseup",()=>{this.dragging=!1}),document.addEventListener("pointerlockchange",()=>{this.pointerLocked=document.pointerLockElement===this.dom}),window.addEventListener("mousemove",e=>{if(this.pointerLocked)this.yaw-=e.movementX*.0024,this.pitch=Math.max(-1.25,Math.min(1.25,this.pitch-e.movementY*.0024));else if(this.dragging){let n=e.clientX-this.lastMouse.x,s=e.clientY-this.lastMouse.y;this.lastMouse.x=e.clientX,this.lastMouse.y=e.clientY,this.yaw-=n*.0024*1.15,this.pitch=Math.max(-1.25,Math.min(1.25,this.pitch-s*.0024*1.15))}})}jumpToPreset(e){let t=hh.find(n=>n.id===e);t&&(t.drive?(this._releaseSourceCab(),this.isDriving=!0,this.cab.root.visible=!0,this.cabPos.set(t.pos[0],0,t.pos[2]),this.cabYaw=t.yaw,this.cabSpeed=8.5,this.cabSteer=0,this.fareMeters=0,this.chaseCamPos.set(t.pos[0],3.5,t.pos[2]-8.5),this.chaseCamLook.set(t.pos[0],1.6,t.pos[2]+10),this.pos.copy(this.cabPos)):(this.isDriving&&this.exitCab(!1),this.pos.set(t.pos[0],t.pos[1],t.pos[2]),this.yaw=t.yaw,this.pitch=t.pitch,this.velY=0,this.onGround=!0),this._applyCamera(1))}_releaseSourceCab(){this.activeSourceCab&&(this.activeSourceCab.source==="parked"?(this.activeSourceCab.obj.taken=!1,this.activeSourceCab.obj.mesh.root.visible=!0):this.activeSourceCab.source==="traffic"&&(this.activeSourceCab.obj.hidden=!1),this.activeSourceCab=null)}enterCabFrom(e){this._releaseSourceCab(),this.activeSourceCab=e,e.source==="parked"?(e.obj.taken=!0,e.obj.mesh.root.visible=!1):e.source==="traffic"&&(e.obj.hidden=!0),this.isDriving=!0,this.cab.root.visible=!0,this.cabPos.set(e.x,0,e.z),this.cabYaw=e.ry,this.cabSpeed=0,this.cabSteer=0;let t=Math.sin(this.cabYaw),n=Math.cos(this.cabYaw);this.chaseCamPos.set(this.cabPos.x-t*7.8,3.2,this.cabPos.z-n*7.8),this.chaseCamLook.set(this.cabPos.x+t*10,1.8,this.cabPos.z+n*10),this.audio&&this.audio.playHorn(!1)}summonAndEnterCab(){this._releaseSourceCab(),this.isDriving=!0,this.cab.root.visible=!0;let e=Math.max(-230,Math.min(240,this.pos.z));this.cabPos.set(4.6,0,e),this.cabYaw=0,this.cabSpeed=0,this.cabSteer=0,this.chaseCamPos.set(4.6,3.2,e-8),this.chaseCamLook.set(4.6,1.8,e+12),this.audio&&this.audio.playHorn(!1)}exitCab(e=!0){if(!this.isDriving)return;this.isDriving=!1,this.cabSpeed=0,this.cab.setBraking(!1),this.cab.root.visible=e;let t=Math.cos(this.cabYaw),n=-Math.sin(this.cabYaw);this.pos.set(this.cabPos.x+t*2.2,.17,this.cabPos.z+n*2.2),ch(this.pos,.5),this.yaw=this.cabYaw+Math.PI,this.pitch=.04,this.velY=0}toggleEnterExitCab(){if(this.isDriving){this.exitCab(!0);return}if(this.cab.root.visible&&Math.hypot(this.cabPos.x-this.pos.x,this.cabPos.z-this.pos.z)<6.5){this.isDriving=!0;let t=Math.sin(this.cabYaw),n=Math.cos(this.cabYaw);this.chaseCamPos.set(this.cabPos.x-t*7.8,3.2,this.cabPos.z-n*7.8);return}let e=this.traffic.findNearestEnterableCab(this.pos.x,this.pos.z,7.5);e&&this.enterCabFrom(e)}getStreetLocationLabel(){let e=this.isDriving?this.cabPos:this.pos,t=It.crossStreets[0],n=1e9;for(let a of It.crossStreets){let o=Math.abs(e.z-a.z);o<n&&(n=o,t=a)}let s="BROADWAY";e.x<-190?s="8 AV":e.x>190?s="6 AV":Math.abs(e.x-2.8)<11.5&&(s="7 AV");let r="TIMES SQUARE";return Ls(e.x,e.z)!==null?r="TKTS RED STEPS \u2022 DUFFY SQ":e.z<-118&&e.z>-195&&e.x<10&&e.x>-48?r="FATHER DUFFY SQUARE":e.z<-195&&e.z>-265&&e.x<10&&e.x>-48?r="TWO TIMES SQUARE":e.z<-35&&e.z>-110&&e.x<22&&e.x>-36?r="MARRIOTT MARQUIS / 1540 BWAY":e.z>130&&e.z<205&&e.x>8&&e.x<65?r="ONE TIMES SQUARE / NASDAQ":Math.abs(e.z-213.5)<22?r="42ND ST CROSSROADS":Math.hypot(e.x+6.8,e.z+90)<6&&(r="TIMES SQUARE HUM (NEUHAUS)"),`${s} & ${t.name}  \u2022  ${r}`}getGroundElevation(e,t){let n=Ls(e,t);if(n!==null)return n;let s=It.avenues["7th"],r=It.avenues["6th"],a=It.avenues["8th"];if(Math.abs(e-s.x)<s.width*.5||Math.abs(e-r.x)<r.width*.5||Math.abs(e-a.x)<a.width*.5)return 0;for(let l of It.crossStreets)if(Math.abs(t-l.z)<l.width*.5)return 0;return .165}update(e){if(this.isDriving?this._updateDriving(e):this._updateWalking(e),this._applyCamera(e),this.isDriving)this.nearCabPrompt=null;else if(this.cab.root.visible&&Math.hypot(this.cabPos.x-this.pos.x,this.cabPos.z-this.pos.z)<6.5)this.nearCabPrompt="Press [E] to re-enter your NYC Yellow Cab";else{let n=this.traffic.findNearestEnterableCab(this.pos.x,this.pos.z,7.5);this.nearCabPrompt=n?"Press [E] to drive NYC Yellow Cab":null}}_updateWalking(e){let t=(this.keys.KeyW||this.keys.ArrowUp?1:0)-(this.keys.KeyS||this.keys.ArrowDown?1:0),n=(this.keys.KeyD||this.keys.ArrowRight?1:0)-(this.keys.KeyA||this.keys.ArrowLeft?1:0),s=this.keys.ShiftLeft||this.keys.ShiftRight,r=s?8.2:4.2,a=-Math.sin(this.yaw),o=-Math.cos(this.yaw),l=Math.cos(this.yaw),c=-Math.sin(this.yaw),h=a*t+l*n,d=o*t+c*n,u=Math.hypot(h,d);u>.001?(h=h/u*r,d=d/u*r,this.bobPhase+=e*(s?12.5:8.5),this.stepAccum+=e*(s?2.8:1.9),this.stepAccum>=1&&this.onGround&&(this.stepAccum=0,this.audio&&this.audio.playFootstep())):this.bobPhase*=Math.max(0,1-e*8),this.pos.x+=h*e,this.pos.z+=d*e,ch(this.pos,.45);let f=this.getGroundElevation(this.pos.x,this.pos.z);this.keys.Space&&this.onGround&&(this.velY=5.4,this.onGround=!1),this.velY-=16.5*e,this.pos.y+=this.velY*e,this.pos.y<=f+.02&&this.velY<=0?(this.pos.y=this.pos.y+(f-this.pos.y)*Math.min(1,e*18),Math.abs(this.pos.y-f)<.08&&(this.pos.y=f),this.velY=0,this.onGround=!0):f>this.pos.y&&f-this.pos.y<=.45&&(this.pos.y=f,this.velY=0,this.onGround=!0),this.lastSpeedMph=0}_updateDriving(e){let t=this.keys.KeyW||this.keys.ArrowUp?1:0,n=this.keys.KeyS||this.keys.ArrowDown?1:0,s=(this.keys.KeyA||this.keys.ArrowLeft?1:0)-(this.keys.KeyD||this.keys.ArrowRight?1:0),r=this.keys.Space?1:0,a=19.5,o=-7,l=!1;if(t)this.cabSpeed+=12.8*e;else if(n)this.cabSpeed>.5?(this.cabSpeed-=22*e,l=!0):this.cabSpeed-=7.5*e;else{let w=4.2*e;Math.abs(this.cabSpeed)<=w?this.cabSpeed=0:this.cabSpeed-=Math.sign(this.cabSpeed)*w}if(r){l=!0;let w=26*e;Math.abs(this.cabSpeed)<=w?this.cabSpeed=0:this.cabSpeed-=Math.sign(this.cabSpeed)*w}this.cabSpeed=Math.max(o,Math.min(a,this.cabSpeed)),this.cab.setBraking(l||n>0);let c=s*.58;this.cabSteer+=(c-this.cabSteer)*Math.min(1,e*10);let h=Math.min(1,Math.abs(this.cabSpeed)/4)*(1-Math.min(.45,Math.abs(this.cabSpeed)/36)),d=this.cabSpeed>=0?1:-1;this.cabYaw+=this.cabSteer*2.55*h*d*e;let u=Math.sin(this.cabYaw),f=Math.cos(this.cabYaw),m=this.cabSpeed*e;this.cabPos.x+=u*m,this.cabPos.z+=f*m,this.fareMeters+=Math.abs(m),ch(this.cabPos,1.55)&&(this.cabSpeed*=-.25);let p=1.05,g=2.35;for(let w=0;w<this.traffic.vehicles.length;w++){let T=this.traffic.vehicles[w];if(T.hidden)continue;let x=T.axis==="z"?T.laneCoord:T.pos,E=T.axis==="z"?T.pos:T.laneCoord,I=T.axis==="z"?T.type==="bus"?1.3:1.05:T.length*.5,R=T.axis==="z"?T.length*.5:T.type==="bus"?1.3:1.05,L=I+p,D=R+(Math.abs(f)*g+Math.abs(u)*p),U=this.cabPos.x-x,B=this.cabPos.z-E;if(Math.abs(U)<L&&Math.abs(B)<D){let V=L-Math.abs(U),J=D-Math.abs(B);V<J?(this.cabPos.x+=(U>=0?1:-1)*(V+.04),this.cabSpeed*=.65):(this.cabPos.z+=(B>=0?1:-1)*(J+.04),this.cabSpeed*=-.2),T.speed=Math.min(T.speed,1),this.audio&&this.traffic.honkCooldown<=0&&(this.traffic.honkCooldown=1.6,this.audio.playHorn(!1,4))}}Ls(this.cabPos.x,this.cabPos.z)!==null&&(this.cabPos.x-=u*m*1.4,this.cabPos.z-=f*m*1.4,this.cabSpeed*=-.2);let y=(t?-.025:0)+(l&&this.cabSpeed>1?.04:0),S=-this.cabSteer*Math.min(1,Math.abs(this.cabSpeed)/14)*.055;this.cabPitch+=(y-this.cabPitch)*Math.min(1,e*8),this.cabRoll+=(S-this.cabRoll)*Math.min(1,e*8),this.cab.root.position.set(this.cabPos.x,0,this.cabPos.z),this.cab.root.rotation.y=this.cabYaw,this.cab.bodyGroup.rotation.x=this.cabPitch,this.cab.bodyGroup.rotation.z=this.cabRoll;let v=m/.34;for(let w of this.cab.wheels)w.rotation.x+=v;for(let w of this.cab.frontPivots)w.rotation.y=this.cabSteer*.72;this.cab.steeringWheel&&(this.cab.steeringWheel.rotation.z=-this.cabSteer*2.4),this.pos.copy(this.cabPos),this.lastSpeedMph=Math.round(Math.abs(this.cabSpeed)*2.237)}_applyCamera(e){if(this.isDriving)if(this.cabCameraMode==="cockpit"){let t=Math.sin(this.cabYaw),n=Math.cos(this.cabYaw),s=Math.cos(this.cabYaw),r=-Math.sin(this.cabYaw);this.camera.position.set(this.cabPos.x+s*.34+t*.08,1.27+this.cabPitch*.3,this.cabPos.z+r*.34+n*.08),this.camera.lookAt(this.cabPos.x+t*30+s*.34,2.35,this.cabPos.z+n*30+r*.34)}else{let t=Math.sin(this.cabYaw),n=Math.cos(this.cabYaw),s=new O(this.cabPos.x-t*7.6,3.15,this.cabPos.z-n*7.6),r=new O(this.cabPos.x+t*14,2.6,this.cabPos.z+n*14),a=Math.min(1,e*6.5);this.chaseCamPos.lerp(s,a),this.chaseCamLook.lerp(r,a),this.camera.position.copy(this.chaseCamPos),this.camera.lookAt(this.chaseCamLook)}else{let t=Math.sin(this.bobPhase)*.045*(this.onGround?1:0);this.camera.position.set(this.pos.x,this.pos.y+this.eyeHeight+t,this.pos.z),this.camera.rotation.order="YXZ",this.camera.rotation.y=this.yaw,this.camera.rotation.x=this.pitch,this.camera.rotation.z=0}}getFareDollars(){return(3+this.fareMeters/100*.7).toFixed(2)}};function Jm(i,e=1337){let t=new Float32Array(i),n=0,s=0,r=0,a=0,o=0,l=0,c=0,h=e>>>0,d=()=>(h=h*1664525+1013904223>>>0,h/4294967296*2-1);for(let u=0;u<i;u++){let f=d();n=.99886*n+f*.0555179,s=.99332*s+f*.0750759,r=.969*r+f*.153852,a=.8665*a+f*.3104856,o=.55*o+f*.5329522,l=-.7616*l-f*.016898,t[u]=(n+s+r+a+o+l+c+f*.5362)*.085,c=f*.115926}return t}function Qm(i=44100,e=.36,t=392,n=493.88){let s=Math.floor(i*e),r=new Float32Array(s);for(let a=0;a<s;a++){let o=a/i,l=Math.min(1,o/.015)*Math.min(1,(e-o)/.045),c=Math.sin(2*Math.PI*t*o)*.55+Math.sin(4*Math.PI*t*o)*.28+Math.sin(6*Math.PI*t*o)*.14,h=Math.sin(2*Math.PI*n*o)*.55+Math.sin(4*Math.PI*n*o)*.26+Math.sin(6*Math.PI*n*o)*.12;r[a]=(c+h)*.36*Math.max(0,l)}return r}function jm(i=44100,e=2){let t=[146.83,220,293.66,369.99,440,587.33],n=[.28,.24,.2,.13,.11,.06],s=Math.floor(i*e),r=new Float32Array(s);for(let a=0;a<s;a++){let o=a/i,l=0;for(let c=0;c<t.length;c++){let h=1+.002*Math.sin(2*Math.PI*(.25+c*.11)*o);l+=Math.sin(2*Math.PI*t[c]*h*o+c*.8)*n[c]}r[a]=l*.35}return r}var Al=class{constructor(){this.ctx=null,this.master=null,this.muted=!1,this.started=!1,this.sirenTimer=18+Math.random()*16,this.ambientHornTimer=7+Math.random()*10,this.engineOsc1=null,this.engineOsc2=null,this.engineGain=null,this.tireGain=null,this.rainGain=null,this.humGain=null,this.crowdGain=null}unlock(){if(this.started){this.ctx&&this.ctx.state==="suspended"&&this.ctx.resume().catch(()=>{});return}let e=window.AudioContext||window.webkitAudioContext;if(e)try{this.ctx=new e,this.started=!0,this._buildGraph()}catch{this.started=!1}}_buildGraph(){let e=this.ctx;this.master=e.createGain(),this.master.gain.value=this.muted?0:.65,this.master.connect(e.destination);let t=e.sampleRate,n=t*4,s=e.createBuffer(1,n,t);s.getChannelData(0).set(Jm(n,4242));let r=e.createBufferSource();r.buffer=s,r.loop=!0;let a=e.createBiquadFilter();a.type="lowpass",a.frequency.value=240;let o=e.createGain();o.gain.value=.42,r.connect(a).connect(o).connect(this.master),r.start();let l=e.createBufferSource();l.buffer=s,l.loop=!0;let c=e.createBiquadFilter();c.type="bandpass",c.frequency.value=680,c.Q.value=1.4,this.crowdGain=e.createGain(),this.crowdGain.gain.value=.14,l.connect(c).connect(this.crowdGain).connect(this.master),l.start();let h=e.createBufferSource();h.buffer=s,h.loop=!0;let d=e.createBiquadFilter();d.type="bandpass",d.frequency.value=2600,d.Q.value=.7,this.rainGain=e.createGain(),this.rainGain.gain.value=0,h.connect(d).connect(this.rainGain).connect(this.master),h.start();let u=e.createBuffer(1,t*2,t);u.getChannelData(0).set(jm(t,2));let f=e.createBufferSource();f.buffer=u,f.loop=!0;let m=e.createBiquadFilter();m.type="lowpass",m.frequency.value=950,this.humGain=e.createGain(),this.humGain.gain.value=0,f.connect(m).connect(this.humGain).connect(this.master),f.start(),this.engineOsc1=e.createOscillator(),this.engineOsc2=e.createOscillator(),this.engineOsc1.type="sawtooth",this.engineOsc2.type="triangle",this.engineOsc1.frequency.value=62,this.engineOsc2.frequency.value=93;let _=e.createBiquadFilter();_.type="lowpass",_.frequency.value=280,this.engFilter=_,this.engineGain=e.createGain(),this.engineGain.gain.value=0,this.engineOsc1.connect(_),this.engineOsc2.connect(_),_.connect(this.engineGain).connect(this.master),this.engineOsc1.start(),this.engineOsc2.start();let p=e.createBufferSource();p.buffer=s,p.loop=!0;let g=e.createBiquadFilter();g.type="bandpass",g.frequency.value=1400,this.tireGain=e.createGain(),this.tireGain.gain.value=0,p.connect(g).connect(this.tireGain).connect(this.master),p.start()}toggleMute(){return this.muted=!this.muted,this.master&&this.ctx&&this.master.gain.setTargetAtTime(this.muted?0:.65,this.ctx.currentTime,.05),this.muted}playHorn(e=!1,t=8){if(!this.started||!this.ctx||this.muted)return;let n=this.ctx,s=n.currentTime,r=e?.28:Math.max(.02,.18/(1+t*.08)),a=e?.34:.22+Math.random()*.18,o=e?392:Math.random()<.5?370:415.3,l=o*1.258,c=Qm(n.sampleRate,a,o,l),h=n.createBuffer(1,c.length,n.sampleRate);h.getChannelData(0).set(c);let d=n.createBufferSource();d.buffer=h;let u=n.createBiquadFilter();u.type="bandpass",u.frequency.value=850,u.Q.value=1.1;let f=n.createGain();f.gain.value=r,d.connect(u).connect(f).connect(this.master),d.start(s)}playFootstep(){if(!this.started||!this.ctx||this.muted)return;let e=this.ctx,t=e.currentTime,n=e.createOscillator();n.type="triangle",n.frequency.setValueAtTime(140+Math.random()*45,t),n.frequency.exponentialRampToValueAtTime(48,t+.055);let s=e.createGain();s.gain.setValueAtTime(.085,t),s.gain.exponentialRampToValueAtTime(.001,t+.065),n.connect(s).connect(this.master),n.start(t),n.stop(t+.07)}_playDistantSiren(){if(!this.started||!this.ctx||this.muted)return;let e=this.ctx,t=e.currentTime,n=e.createOscillator();n.type="sine",n.frequency.setValueAtTime(620,t),n.frequency.linearRampToValueAtTime(1060,t+1.4),n.frequency.linearRampToValueAtTime(600,t+3),n.frequency.linearRampToValueAtTime(1040,t+4.4),n.frequency.linearRampToValueAtTime(590,t+5.8);let s=e.createGain();s.gain.setValueAtTime(1e-4,t),s.gain.linearRampToValueAtTime(.032,t+1.2),s.gain.linearRampToValueAtTime(.028,t+4.2),s.gain.exponentialRampToValueAtTime(1e-4,t+6),n.connect(s).connect(this.master),n.start(t),n.stop(t+6.1)}update(e,t,n,s,r){if(!this.started||!this.ctx)return;let a=this.ctx.currentTime;this.rainGain.gain.setTargetAtTime(r*.24,a,.2);let o=Math.hypot(t.x+6.8,t.z+90),l=Math.max(0,1-o/16)**2*.42;this.humGain.gain.setTargetAtTime(l,a,.15);let c=Math.abs(t.x)<42&&t.z>-190&&t.z<200;if(this.crowdGain.gain.setTargetAtTime(c?.16:.06,a,.3),n){let h=Math.abs(s),d=h%6.5/6.5,u=54+h*4.8+d*18;this.engineOsc1.frequency.setTargetAtTime(u,a,.08),this.engineOsc2.frequency.setTargetAtTime(u*1.505,a,.08),this.engFilter.frequency.setTargetAtTime(220+h*32,a,.08),this.engineGain.gain.setTargetAtTime(.11+Math.min(.1,h*.006),a,.1),this.tireGain.gain.setTargetAtTime(Math.min(.16,h*.009),a,.1)}else this.engineGain.gain.setTargetAtTime(0,a,.12),this.tireGain.gain.setTargetAtTime(0,a,.12);this.sirenTimer-=e,this.sirenTimer<=0&&(this.sirenTimer=26+Math.random()*28,this._playDistantSiren()),this.ambientHornTimer-=e,this.ambientHornTimer<=0&&(this.ambientHornTimer=9+Math.random()*14,this.playHorn(!1,18+Math.random()*35))}};function D0(i){let e=document.createElement("div");e.id="ts-hud",e.innerHTML=`
    <div class="hud-top-left">
      <div class="nyc-street-sign" id="hud-corner">7 AV &amp; W 46 ST \u2022 DUFFY SQUARE</div>
      <div class="hud-subrow">
        <span class="hud-pill" id="hud-weather">Post-Rain Twilight</span>
        <span class="hud-pill" id="hud-mode">ON FOOT</span>
      </div>
    </div>

    <div class="hud-top-right">
      <div class="hud-bar" id="hud-presets"></div>
      <div class="hud-bar hud-actions">
        <button class="hud-btn" data-act="time" title="Cycle Time of Day (T)">[T] Time</button>
        <button class="hud-btn" data-act="rain" title="Toggle Rain (R)">[R] Rain</button>
        <button class="hud-btn hud-btn-gold" data-act="ball" title="Trigger NYE Ball Drop (N)">[N] Ball Drop</button>
        <button class="hud-btn" data-act="cab" title="Hop into NYC Yellow Cab (G)">[G] Drive Cab</button>
        <button class="hud-btn" data-act="mute" id="btn-mute" title="Toggle NYC Sound (M)">[M] Sound</button>
        <button class="hud-btn" data-act="help" title="Show/Hide Full Controls (?)">[?] Controls</button>
      </div>
    </div>

    <div class="hud-prompt hidden" id="hud-prompt"></div>

    <div class="hud-taxi-bar hidden" id="hud-taxi">
      <div class="taxi-badge">NYC TAXI \u2022 4Y82</div>
      <div class="taxi-stat"><span class="taxi-val" id="taxi-mph">0</span><span class="taxi-unit">MPH</span></div>
      <div class="taxi-divider"></div>
      <div class="taxi-stat"><span class="taxi-unit">FARE</span><span class="taxi-fare" id="taxi-fare">$3.00</span></div>
      <div class="taxi-divider"></div>
      <div class="taxi-hints">[C] View \u2022 [H] Horn \u2022 [Space] Brake \u2022 [E] Exit Cab</div>
    </div>

    <div class="hud-controls-strip" id="hud-strip">
      <span><b>WASD</b> Move / Drive</span>
      <span><b>Mouse Drag / Dbl-Click</b> Look</span>
      <span><b>Shift</b> Sprint</span>
      <span><b>Space</b> Jump / Brake</span>
      <span><b>E</b> Enter/Exit Cab</span>
      <span><b>1\u20136</b> Corners</span>
      <span><b>T</b> Time</span>
      <span><b>R</b> Rain</span>
      <span><b>N</b> Ball Drop</span>
    </div>

    <div class="hud-help-modal hidden" id="hud-help">
      <div class="help-card">
        <div class="help-title">TIMES SQUARE, NEW YORK \u2014 CONTROLS</div>
        <div class="help-grid">
          <div><b>W A S D / Arrows</b></div><div>Walk around Times Square, climb the 27 TKTS Red Steps, or drive your NYC Yellow Cab</div>
          <div><b>Mouse Drag / Double-Click</b></div><div>Look around smoothly (Double-click canvas for pointer-lock free-look; Esc to release)</div>
          <div><b>Shift / Space</b></div><div>Sprint / Jump on foot \u2014 Handbrake while driving</div>
          <div><b>E or F</b></div><div>Enter any nearby Yellow Cab (or exit back onto the street)</div>
          <div><b>G</b></div><div>Instantly hail &amp; jump behind the wheel of a Yellow Cab on 7th Ave</div>
          <div><b>C / H (in Cab)</b></div><div>Toggle Chase / Taxi Driver Cockpit view \u2022 Honk NYC dual-tone horn</div>
          <div><b>1 \u2013 6</b></div><div>Jump straight to iconic corners (Duffy Sq, 45th &amp; Bway, One TS &amp; Nasdaq, Top of TKTS, 42nd St, Cab)</div>
          <div><b>T / R / N / M</b></div><div>Cycle Time of Day \u2022 Toggle Rain \u2022 Trigger NYE Ball Drop \u2022 Mute/Unmute Sound</div>
        </div>
        <div class="help-tip">Tip: Stand on the subway grate on the pedestrian island between 45th &amp; 46th St to hear Max Neuhaus\u2019s hidden "Times Square" sound installation.</div>
        <button class="hud-btn hud-btn-gold help-close" id="btn-help-close">Resume Exploring</button>
      </div>
    </div>
  `,document.body.appendChild(e);let t=e.querySelector("#hud-presets");for(let u of hh){let f=document.createElement("button");f.className="hud-btn",f.textContent=`[${u.id}] ${u.name}`,f.addEventListener("click",m=>{m.stopPropagation(),i.onPreset(u.id)}),t.appendChild(f)}let n=e.querySelector("#hud-corner"),s=e.querySelector("#hud-weather"),r=e.querySelector("#hud-mode"),a=e.querySelector("#hud-prompt"),o=e.querySelector("#hud-taxi"),l=e.querySelector("#taxi-mph"),c=e.querySelector("#taxi-fare"),h=e.querySelector("#hud-help"),d=e.querySelector("#btn-mute");return e.querySelectorAll("[data-act]").forEach(u=>{u.addEventListener("click",f=>{f.stopPropagation();let m=u.dataset.act;m==="time"?i.onCycleTime():m==="rain"?i.onToggleRain():m==="ball"?i.onBallDrop():m==="cab"?i.onSummonCab():m==="mute"?i.onToggleMute():m==="help"&&h.classList.toggle("hidden")})}),e.querySelector("#btn-help-close").addEventListener("click",u=>{u.stopPropagation(),h.classList.add("hidden")}),window.addEventListener("keydown",u=>{u.key==="?"||u.code==="Slash"||u.code==="F1"?h.classList.toggle("hidden"):u.code==="Escape"&&!h.classList.contains("hidden")&&h.classList.add("hidden")}),{update({corner:u,weatherLabel:f,raining:m,isDriving:_,speedMph:p,fare:g,nearCabPrompt:y,muted:S,ballCountdown:v}){n.textContent=u,s.textContent=m?`${f} \u2022 Rain`:f,r.textContent=_?"NYC YELLOW CAB":"ON FOOT",r.classList.toggle("pill-taxi",_),d.textContent=S?"[M] Muted":"[M] Sound",v>=0?(a.textContent=`NEW YEAR'S EVE BALL DROP \u2014 ${Math.ceil(v)}...`,a.classList.remove("hidden")):y?(a.textContent=y,a.classList.remove("hidden")):a.classList.add("hidden"),_?(o.classList.remove("hidden"),l.textContent=String(p),c.textContent=`$${g}`):o.classList.add("hidden")},setVisible(u){e.style.display=u?"":"none"}}}function U0(){let i=document.getElementById("app"),e=new dl({antialias:!1,powerPreference:"high-performance",stencil:!1});e.setPixelRatio(Math.min(window.devicePixelRatio||1,1.5)),e.setSize(window.innerWidth,window.innerHeight),e.toneMapping=Gi,e.toneMappingExposure=1.12,e.shadowMap.enabled=!0,e.shadowMap.type=Mo,i.appendChild(e.domElement);let t=new nr,n=new nn(62,window.innerWidth/window.innerHeight,.25,1150),s=new ml(t,e),r=M0(e,t,n),a=S0(),o=b0(t,a),l=E0(t),c=T0(t),h=w0(t),d=new Sl,u=R0(t,d),f=new El(t,d),m=new Tl(t,d),_=new Al;f.onHonk=(L,D)=>{let U=Math.hypot(L-p.pos.x,D-p.pos.z);_.playHorn(!1,U)};let p=new wl(t,n,e.domElement,f,_);function g(){let L=s.currentMode;a.setWindowEmissive(L.windowEmissive),c.setBoost(L.billboardBoost),r.setBloom(L.bloomStrength,L.bloomThreshold)}g();let y=D0({onPreset:L=>{_.unlock(),p.jumpToPreset(L)},onCycleTime:()=>{_.unlock(),s.cycleTimeOfDay(),g()},onToggleRain:()=>{_.unlock(),s.toggleRain(),g()},onBallDrop:()=>{_.unlock(),h.triggerBallDrop(p.pos)},onSummonCab:()=>{_.unlock(),p.isDriving||p.summonAndEnterCab()},onToggleMute:()=>{_.unlock(),_.toggleMute()}});window.addEventListener("keydown",L=>{L.repeat||(_.unlock(),L.code>="Digit1"&&L.code<="Digit6"?p.jumpToPreset(parseInt(L.code.slice(5),10)):L.code==="KeyT"?(s.cycleTimeOfDay(),g()):L.code==="KeyR"?(s.toggleRain(),g()):L.code==="KeyN"?h.triggerBallDrop(p.pos):L.code==="KeyM"&&_.toggleMute())}),window.addEventListener("resize",()=>{let L=window.innerWidth,D=window.innerHeight;n.aspect=L/D,n.updateProjectionMatrix(),e.setSize(L,D),r.resize(L,D)});let S=new URLSearchParams(window.location.search);if(S.has("preset")&&p.jumpToPreset(parseInt(S.get("preset"),10)),S.has("time")){let L=bi.findIndex(D=>D.id===S.get("time"));L>=0&&(s.applyMode(L),g())}S.get("rain")==="1"&&(s.toggleRain(),g()),S.get("ball")==="1"&&h.triggerBallDrop(p.pos),S.get("hud")==="0"&&y.setVisible(!1);let v=0,w=0,T=r.render.bind(r);e.info.autoReset=!1,window.__ts={stats:()=>({calls:v,triangles:w,geometries:e.info.memory.geometries,textures:e.info.memory.textures,mode:s.currentMode.id,raining:s.raining,isDriving:p.isDriving,cabCam:p.cabCameraMode,corner:p.getStreetLocationLabel(),pos:[Number(p.pos.x.toFixed(2)),Number(p.pos.y.toFixed(2)),Number(p.pos.z.toFixed(2))]}),jump:L=>p.jumpToPreset(L),setCam:(L,D,U,B,V)=>{p.isDriving&&p.exitCab(!1),p.pos.set(L,D,U),p.yaw=B,p.pitch=V,p._applyCamera(1)},setTime:L=>{let D=bi.findIndex(U=>U.id===L);D>=0&&(s.applyMode(D),g())},setRain:L=>{s.setRainImmediate(L),g()},setCabCam:L=>{p.cabCameraMode=L},ballDrop:()=>h.triggerBallDrop(p.pos)};let x=performance.now(),E=0,I=0;function R(L){requestAnimationFrame(R);let D=Math.min(.05,Math.max(.001,(L-x)*.001));x=L,E+=D,d.update(D),p.update(D);let U=p.isDriving?p.cabPos:p.pos;s.update(E,D,n.position);let B=s.currentMode.id==="day"?.16:s.currentMode.id==="sunset"?.55:1.05;if(l.update(E,s.wetness,s.rainIntensity,B),o.update(E),c.update(E),h.update(E,D,c),u.update(E,D),f.update(D,p.pos,p.cabPos,p.isDriving),m.update(E,D,p.pos,p.cabPos,p.isDriving),_.update(D,U,p.isDriving,p.cabSpeed,s.rainIntensity),e.info.reset(),T(),v=e.info.render.calls,w=e.info.render.triangles,I+=D,I>=.1){I=0;let V=h.getBallDropState();y.update({corner:p.getStreetLocationLabel(),weatherLabel:s.currentMode.label,raining:s.raining,isDriving:p.isDriving,speedMph:p.lastSpeedMph,fare:p.getFareDollars(),nearCabPrompt:p.nearCabPrompt,muted:_.muted,ballCountdown:V.countdown})}}requestAnimationFrame(R)}document.readyState==="loading"?document.addEventListener("DOMContentLoaded",U0):U0();})();
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2026 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
