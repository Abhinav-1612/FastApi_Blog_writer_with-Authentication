import React from 'react';
import {Routes ,Route} from "react-router-dom";

// Import all pages
import Navbar from './components/navbar';
import Posts from './pages/Posts';
import Login from './pages/Login';
import Signup from './pages/Signup';
import CreatePost from './pages/CreatePost';
import EditPost from './pages/EditPost';
import AllUsers from './pages/ALLusers';  


//routes
function App() {
  return (
    <>
    <Navbar/>
    <div className="container mt-4">
        <Routes>  
          <Route path="/" element={<Posts />} />
          <Route path="/login" element={<Login />} />
          <Route path="/signup" element={<Signup />} />
          <Route path="/users" element={<AllUsers />} />
          <Route path="/create-post" element={<CreatePost />} />
          <Route path="/edit-post/:id" element={<EditPost />} />
        </Routes>
      </div>
    </>
  );
}

export default App;
