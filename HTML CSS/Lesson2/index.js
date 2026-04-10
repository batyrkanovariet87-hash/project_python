const c = document.querySelector('canvas')
const w = c.width;
const H = c.height;
const $ = c.getContext('2d');

function drawRect(x, y, w, h, color) {
    $.fillStyle = color,
    $.fillRect(x, y, w, h);
}

drawRect(0, 0, w, w, 'black');

const user = {
x: 0,
y: h/2 - 50,
width: 10,
height: 100,
color: 'white',
score: 0
};

const com = {
x: w - 10,
y: H / 2 - 50,
width: 10,
height: 100,
color: 'white',
score: 0
}

const not = {
X: w/2 - 1,
Y: 0,
width: 2,
height: 10,
color: 'white'
}

const ball = {
x: W/2,
y: H/2,
speed: 7,
cx: 5,
cy: 5,
r: 10,
color: 'white'
}

function drawCircle(x, y, r, color) {
$.fillStyle = color,
$.beginPath(),
$.arc(x, y, r, 0.2*Math.PI)
$.closePath()
$.fill
}

function drawText(text, x, y, color) {
$.fillStyle = color,
$.font = '75px fantasy',
$.fillText(text, x, y)
}

function drawNeo() {
    for (let i = 0; i < H; i += 15){
        drawRect(net.x, net.y + i, net.width, net.height, net.color)
    }
}

function collision(b, p) {
p.top = p.y;
p.bottom = p.y + p.height;
p.left = p.x 
p.right = p.x + p.width;

b.top = b.y - b.r,
b.bottom = b.y + b.r;
b.left = b.x - b.r;
b.right = b.x + b.r;

return (
    p.left < b.right && p.top < b.bottom && p.right > b.left && p.bottom > b.top
)
}

function update() {
    if(ball.x - ball.r < 0) {
com.score++;
resetBall()
    }else if(ball.x + ball.r > w) {
        user.score++;
        resetBall()
    }
}
ball.x += ball.cx;
ball.y += ball.cy;

com.y += (ball.y - (com.y + com.height / 2)) * 0,1

