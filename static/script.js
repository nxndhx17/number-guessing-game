// Confetti when winning

const message = document.getElementById("message")

if(message && message.innerText.includes("Correct")){

confetti({

particleCount:200,
spread:120,
origin:{y:0.6}

})

}


// Particle background

particlesJS("particles-js", {

particles:{

number:{value:60},

size:{value:3},

move:{speed:2},

line_linked:{enable:true},

},

});