// #here usera can edit the post 

import React, {useState , useEffect} from "react";
import { useNavigate,useParams } from "react-router-dom";

const API_URL="http://127.0.0.1:8000"

function EditPost(){
    const{id}=useParams();
    const navigate =useNavigate();

    const[title,setTitle]=useState("");
    const[content,setContent]=useState("");

    const token=localStorage.getItem("token");
    
    useEffect(()=>{
        const fetchPost=async ()=>{
            const res =await fetch(`${API_URL}/posts/${id}/`);
            const data =await res.json();
            setTitle(data.title);
            setContent(data.content);
        };
        fetchPost();
    }, [id]);

    const handleSubmit = async (e) => {
        e.preventDefault();
        const res = await fetch(`${API_URL}/posts/${id}/`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json",
                Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify({
                title: title,
                content: content
            })
        });

        if (res.ok) {
            navigate("/");
        } else {
            alert("Error updating post");
        }
    };

    return (
        <div className="container mt-4">
            <h2>Edit Post</h2>
            <form onSubmit={handleSubmit}> 
                <div className="mb-3">
                    <label> Title </label>
                    <input type="text" className="form-control" value={title} onChange={(e)=>setTitle(e.target.value)} required />
                </div>
                <div className="mb-3">
                    <label> Content </label>
                    <textarea className="form-control" value={content} onChange={(e)=>setContent(e.target.value)} required />
                </div>
                <button type="submit" className="btn btn-primary">Update Post </button>
            </form>
        </div>
    );
}

export default EditPost;
