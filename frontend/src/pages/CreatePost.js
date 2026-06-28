import React,{useState} from "react";
import { useNavigate } from "react-router-dom";

const API_URL="http://127.0.0.1:8000"

function CreatePost(){

    const[title,setTitle]=useState("");
    const[content,setContent]=useState("");
    const navigate=useNavigate();

    const token=localStorage.getItem("token");

    const handleSubmit=async(e)=>{
        e.preventDefault();
        const res =await fetch(`${API_URL}/posts`,{ //fetching POST request
            method:"POST",
            headers:{
                "Content-Type":"application/json",
                 Authorization:`Bearer ${token}`, 
            },
            body:JSON.stringify({
                title:title,
                content:content
            }),
           
        });
         if (res.ok){
                navigate("/");
            }
            else{
                alert("Error creating post");
            }
    };
    return (
        <div className="container mt-4">
            <h2>Create Post</h2>
            <form onSubmit={handleSubmit}> 
                <div className="mb-3">
                    <label> Title </label>
                    <input type="text" className="form-control" value={title} onChange={(e)=>setTitle(e.target.value)} required />
                </div>
                <div className="mb-3">
                    <label> Content </label>
                    <textarea className="form-control" value={content} onChange={(e)=>setContent(e.target.value)} required />
                </div>
                <button type="submit" className="btn btn-primary">Create Post </button>
            </form>
        </div>
    )
}

export default CreatePost;