import React from 'react';
import Tabs from './AppTabs';

function Home({ setPage }) {
  return (
    <div className="container mt-5">
      <h2 className="text-center mb-4">Welcome Home</h2>
      <Tabs />
      <button className="btn btn-danger w-100 mt-3" onClick={() => setPage('login')}>Logout</button>
    </div>
  );
}

export default Home;