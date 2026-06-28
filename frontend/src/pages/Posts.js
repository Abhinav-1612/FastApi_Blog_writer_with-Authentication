import React ,{useState,useEffect} from "react";
import {Link } from "react-router-dom";

const API_URL="http://127.0.0.1:8000";

function Posts(){
    const[posts,setPosts]=useState([]);
    const token=localStorage.getItem("token");
    const loggedInUserId=localStorage.getItem("user_id");

    console.log(loggedInUserId)
    const fetchPosts=async()=>{
        const res =await fetch (`${API_URL}/posts/`)
        const data = await res.json()
        setPosts(data);
    } 
    useEffect(()=>{
        fetchPosts(); },[]);

        //for delete 
    const handleDelete=async(id)=>{
        const res=await fetch(`${API_URL}/posts/${id}`,{
            method: "DELETE",
            headers:{
                Authorization: `Bearer ${token}`
            }
        });

        if (res.ok){
            setPosts(posts.filter(p=>p.id!=id));
        }
        else{
            alert("You can delete only your own Post");
        }
    };

    return (
        <div>
            <h3>All Posts</h3>
                {posts.map((post) => (
                    <div className="card my-2 p-3" key={post.id}>
                        <h5>{post.title}</h5>
                        <p>{post.content}</p>
                        <small className="text-muted">Author ID: {post.author}</small>
                        {token && parseInt(loggedInUserId) === post.author_id && ( // showing button of post only to the logged in user only 
                            <div className="mt-2">
                                <Link className="btn btn-warning btn-sm me-2" to={`/edit-post/${post.id}`}>Edit</Link>
                                <button className="btn btn-danger btn-sm" onClick={() => handleDelete(post.id)}>Delete</button>
                            </div>
                        )}
                    </div>
                ))}
        </div>
    );
}

export default Posts;