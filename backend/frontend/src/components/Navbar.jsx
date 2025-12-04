// src/components/Navbar.jsx
import React from "react";
import { Link, useNavigate } from "react-router-dom";
import { AppBar, Toolbar, Typography, Button } from "@mui/material";

const Navbar = ({ userRole }) => {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("role");
    navigate("/"); // navigate instead of full reload
  };

  return (
    <AppBar position="static" sx={{ backgroundColor: "#1976d2" }}>
      <Toolbar>
        <Typography variant="h6" sx={{ flexGrow: 1 }}>
          SPAAS
        </Typography>

        <Button color="inherit" component={Link} to="/dashboard">
          Dashboard
        </Button>

        <Button color="inherit" component={Link} to="/projects">
          Projects
        </Button>

        {userRole === "student" && (
          <Button color="inherit" component={Link} to="/add-project">
            Add Project
          </Button>
        )}

        {userRole && (
          <Button color="inherit" onClick={handleLogout}>
            Logout
          </Button>
        )}
      </Toolbar>
    </AppBar>
  );
};

export default Navbar;
