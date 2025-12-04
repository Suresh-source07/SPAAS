// src/App.js
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { useEffect, useState } from 'react';
import Navbar from './components/Navbar';
import ProjectList from './pages/ProjectList';
import AddProject from './pages/AddProject';
import Dashboard from './pages/Dashboard';

function App() {
  const [userRole, setUserRole] = useState(null);

  useEffect(() => {
    const role = localStorage.getItem('role');
    setUserRole(role);
  }, []);

  return (
    <Router>
      <Navbar userRole={userRole} />
      <div className="p-6">
        <Routes>
          <Route path="/projects" element={<ProjectList />} />
          <Route path="/add-project" element={<AddProject />} />
          <Route path="/dashboard" element={<Dashboard />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
