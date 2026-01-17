
import React, { useState } from 'react';
import Login from './components/Login';
import Register from './components/Register';
import Home from './components/Home';
import AppNavbar from './components/AppNavBar'
import 'bootstrap/dist/css/bootstrap.min.css';

function App() {
  const [page, setPage] = useState('login');
  const isLoggedIn = !!localStorage.getItem("userId");
  return (
    <>
    <AppNavbar />
      {page === 'login' && <Login setPage={setPage} />}
      {page === 'register' && <Register setPage={setPage} />}
      {page === 'home' && <Home setPage={setPage} />}
    </>
  );
}

export default App;