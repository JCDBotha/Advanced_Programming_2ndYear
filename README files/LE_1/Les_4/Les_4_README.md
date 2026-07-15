Alright Cindy 🌸 — let’s strip this **Lesson 4: Minimum Authentication with FastAPI** down to the essentials so you can see the big picture without drowning in detail.  


![Lesson 4 diagram Authentication](C:/NGPRO262/Advanced_Programming_2ndYear/Images/LE_1.4.png)
---

## 🧩 Core Idea
Authentication = **proving who a user is**.  
- A user registers with a password.  
- Later they log in with that password.  
- If correct, they get a **JWT token**.  
- That token is proof of identity for future requests.  

---

## 🔑 Key Concepts
- **Never store plain text passwords** → always store a **hash** (scrambled version).  
- **Use libraries** like `passlib` (for hashing) and `python-jose` (for JWTs).  
- **JWT token** = a signed “ticket” that says *this user is authenticated*.  
- **Protected routes** check for a valid token before allowing access.  

---

## ⚙️ Flow Step by Step
1. **User registers**  
   - They send name, email, password.  
   - Password is hashed → stored in DB as `hashed_password`.  
   - Plain password is never saved.  

2. **User logs in**  
   - They send email + password.  
   - System fetches user by email.  
   - Password is verified against the stored hash.  
   - If correct → system creates a **JWT token** and returns it.  

3. **User accesses protected route**  
   - They include the token in the `Authorization` header:  
     ```
     Bearer <token>
     ```  
   - FastAPI checks the token.  
   - If valid → user is allowed in.  
   - If invalid/expired → 401 Unauthorized error.  

---

## 🧠 Why this matters
- **Hashing passwords** protects users if your database is leaked.  
- **JWT tokens** let your API know “this request comes from a logged‑in user.”  
- **Protected routes** ensure only authenticated users can access sensitive data.  

---

## 🎨 Simple Analogy
Think of it like a **club**:  
- Registration = signing up for membership.  
- Login = showing your ID at the door.  
- JWT token = the stamp on your hand that proves you’re allowed inside.  
- Protected route = VIP area that only stamped members can enter.  

---

