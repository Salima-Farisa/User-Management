document.getElementById('forgotpasswordform').addEventListener('submit', function(event){
    let valid = true;
    const username = document.getElementById('username').value.trim();
    if (!username) {
        document.getElementById("usernameerror").textContent = 'Username is required';
        valid = false;
    }
    const pass1 = document.getElementById('password').value.trim();
    if (!pass1) {
        document.getElementById("pass1error").textContent = 'Password is required';
        valid = false;
    }
    const pass2 = document.getElementById('password2').value.trim();
    if (!pass2) {
        document.getElementById("pass2error").textContent = 'Password is required';
        valid = false;
    }
    if (pass1 && pass2 && pass1 !== pass2) {
        document.getElementById('pass2error').textContent = 'Passwords do not match';
        valid = false;
    }
    if(!valid){
        event.preventDefault()
   }
});