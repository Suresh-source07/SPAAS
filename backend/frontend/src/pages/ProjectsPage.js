// src/pages/ProjectsPage.js
import { useEffect, useState } from "react";
import axios from "axios";

function ProjectsPage() {
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchProjects = () => {
      setLoading(true);
      axios.get("http://localhost:8000/api/projects/", {
        withCredentials: true, // ✅ Ensures cookies (auth) are sent
      })
        .then((res) => {
          console.log("API Response:", res.data);
          setProjects(res.data);
          setLoading(false);
        })
        .catch((err) => {
          console.error("Error fetching projects:", err.response?.data || err.message);
          setError(err.message);
          setLoading(false);
        });
    };

    fetchProjects();
    const interval = setInterval(fetchProjects, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div>
      <h1>Project List</h1>
      {loading && <p>Loading projects...</p>}
      {error && <p>Error: {error}</p>}
      <ul>
        {!loading && !error && projects.length === 0 ? (
          <li>No projects found</li>
        ) : (
          projects.map((project) => (
            <li key={project.id || project.pk}>{project.title}</li>
          ))
        )}
      </ul>
    </div>
  );
}

export default ProjectsPage;
