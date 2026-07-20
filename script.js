function checkQuiz() {

let score = 0;

let answers = document.querySelectorAll('input[type="radio"]:checked');

answers.forEach(answer => {
    score += Number(answer.value);
});

let result = document.getElementById("result");

result.style.display = "block";

if(score==5){

result.innerHTML=
"🎉 Congratulations!<br><br>You scored <b>5/5</b>.<br>You have successfully completed the Phishing Awareness Training.<br><br><a href='certificate.html' class='btn btn-primary'>View Certificate</a>";

}
else{

result.innerHTML=
"You scored <b>"+score+"/5</b>.<br>Review the training and try again!";

}

}