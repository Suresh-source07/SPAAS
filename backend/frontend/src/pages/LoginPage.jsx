// src/pages/LoginPage.jsx
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Container, TextField, Button, Typography, Paper, Box } from '@mui/material';

const LoginPage = () => {
  const [role, setRole] = useState('');
  const navigate = useNavigate();

  const handleLogin = () => {
    const trimmedRole = role.trim().toLowerCase();
    if (trimmedRole === 'student' || trimmedRole === 'admin') {
      localStorage.setItem('role', trimmedRole);
      navigate('/dashboard');
    } else {
      alert('Please enter a valid role: "student" or "admin"');
    }
  };

  return (
    <Container maxWidth="sm">
      <Paper elevation={3} sx={{ mt: 10, p: 4 }}>
        <Typography variant="h5" gutterBottom>
          Login to SPAAS
        </Typography>
        <Box display="flex" flexDirection="column" gap={2}>
          <TextField
            label="Enter role (student/admin)"
            variant="outlined"
            value={role}
            onChange={(e) => setRole(e.target.value)}
            required
          />
          <Button variant="contained" onClick={handleLogin}>
            Login
          </Button>
        </Box>
      </Paper>
    </Container>
  );
};

export default LoginPage;
