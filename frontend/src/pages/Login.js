import React, { useState } from "react";
import { useNavigate } from "react-router-dom";

const API_URL = "http://127.0.0.1:8000";

function Login() {
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const navigate = useNavigate();

    const handleSubmit = async (e) => {
        e.preventDefault();
        try{
        const res = await fetch(`${API_URL}/login`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                email,
                password,
            }),
        });
        const data =await res.json();
        if (res.ok){
            localStorage.setItem("token",data.access_token);
            localStorage.setItem("username",data.user.username); // store username
            localStorage.setItem("user_id",data.user.id); //store user id 
            navigate("/");
        }
        else {
            alert(data.detail);
        }
    }
        catch(err){
            console.error(err);
        }
    };
    //frontend
    return (
        <div className="container mt-4">
            <h2>Login</h2>
            <form onSubmit={handleSubmit}> 
                <div className="mb-3">
                    <label> Email </label>
                    <input type="email" className="form-control" value={email} onChange={(e)=>setEmail(e.target.value)} required />
                </div>
                <div className="mb-3">
                    <label> Password </label>
                    <input type="password" className="form-control" value={password} onChange={(e)=>setPassword(e.target.value)} required />
                </div>
                <button type="submit" className="btn btn-primary">Login </button>
            </form>
        </div>
    );
}

export default Login;