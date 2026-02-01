document.getElementById('adduserform').addEventListener('submit', function(event) {
   
    let valid = true;
    console.log(valid)

    const error = document.getElementsByClassName('error')

    for (let i = 0; i < error.length; i++) {
        error[i].textContent = '';
    }
    
    // Validate each field individually
    const fname = document.getElementById('fname').value.trim();
    const lname = document.getElementById('lname').value.trim();
    const username = document.getElementById('username').value.trim();
    const email = document.getElementById('email').value.trim();
    const mobile = document.getElementById('mobile').value.trim();
    const address=document.getElementById('address').value.trim();
    const pass1 = document.getElementById('pass1').value.trim();   
    const pass2 = document.getElementById('pass2').value.trim();
    
    const strongPassword = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$/;
    const text ="Password must be 8 charecters with  one uppercase, one lowercase, one digit and 1 special character"

    const emailpattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!fname) {
        error[0].textContent = 'This field is required';
        valid = false;
    }
    
    if (!lname) {
        error[1].textContent = 'This field is required';
        valid = false;
    }
 
    if (!username) {
        error[2].textContent = 'This field is required';
        valid = false;
    }

    if(!pass1){
        error[3].textContent = 'This field is required';
        valid = false;
    }
    else if (!strongPassword.test(pass1)) {
        document.getElementById("pass1error").textContent = text;
        valid = false;
    }

    if(!pass2){
        error[4].textContent = 'This field is required';
        valid = false;
    }

    if (!email) {
        error[5].textContent = 'This field is required';
        valid = false;
    }
    else if (!emailpattern.test(email)) {
        error[5].textContent = 'Enter a valid email address';
        valid = false;
    }

    if (!mobile) {
        error[6].textContent = 'This field is required';
        valid = false;
    }

    if(!address){
        error[7].textContent = 'This field is required';
        valid = false;
    }
    
    if (pass1 && pass2 && pass1 !== pass2) {
        document.getElementById('passworderror').textContent = 'Passwords do not match';
        valid = false;
    }
 
console.log(valid)
   if(!valid){
    event.preventDefault()
   }
});
