// src/pages/AddProject.jsx
import {
  Box,
  Button,
  Container,
  TextField,
  Typography,
  Paper,
} from '@mui/material';
import axios from 'axios';
import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';

const AddProject = () => {
  const [project, setProject] = useState({
    title: '',
    description: '',
    techStack: '',
    link: '',
    studentName: '',
  });

  const navigate = useNavigate();

  useEffect(() => {
    const role = localStorage.getItem('role');
    if (role !== 'student') {
      navigate('/dashboard');
    }
  }, [navigate]);

  const handleChange = (e) => {
    setProject({ ...project, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await axios.post('http://localhost:8000/api/projects', project);
      navigate('/projects');
    } catch (error) {
      console.error('Error adding project:', error);
      alert('Something went wrong!');
    }
  };

  return (
    <Container maxWidth="sm">
      <Paper elevation={3} sx={{ p: 4, mt: 5 }}>
        <Typography variant="h5" gutterBottom>
          Add New Project
        </Typography>
        <Box component="form" onSubmit={handleSubmit}>
          <TextField
            name="studentName"
            label="Your Name"
            fullWidth
            margin="normal"
            required
            value={project.studentName}
            onChange={handleChange}
          />
          <TextField
            name="title"
            label="Project Title"
            fullWidth
            margin="normal"
            required
            value={project.title}
            onChange={handleChange}
          />
          <TextField
            name="description"
            label="Description"
            fullWidth
            multiline
            rows={4}
            margin="normal"
            required
            value={project.description}
            onChange={handleChange}
          />
          <TextField
            name="techStack"
            label="Tech Stack (comma separated)"
            fullWidth
            margin="normal"
            value={project.techStack}
            onChange={handleChange}
          />
          <TextField
            name="link"
            label="Project Link"
            fullWidth
            margin="normal"
            value={project.link}
            onChange={handleChange}
          />
          <Button type="submit" variant="contained" fullWidth sx={{ mt: 2 }}>
            Submit
          </Button>
        </Box>
      </Paper>
    </Container>
  );
};

export default AddProject;
