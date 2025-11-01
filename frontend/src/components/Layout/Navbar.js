import React from 'react';
import { Navbar as BootstrapNavbar, Nav, Container } from 'react-bootstrap';
import { LinkContainer } from 'react-router-bootstrap';
import { useNavigate } from 'react-router-dom';

function Navbar({ isAuthenticated, handleLogout }) {
  const navigate = useNavigate();

  const handleLogoutClick = () => {
    handleLogout();
    navigate('/login');
  };

  return (
    <BootstrapNavbar bg="primary" variant="dark" expand="lg">
      <Container>
        <BootstrapNavbar.Brand>Calorie Tracker</BootstrapNavbar.Brand>
        <BootstrapNavbar.Toggle aria-controls="basic-navbar-nav" />
        <BootstrapNavbar.Collapse id="basic-navbar-nav">
          {isAuthenticated ? (
            <Nav className="ms-auto">
              <Nav.Link as={LinkContainer} to="/">
                Dashboard
              </Nav.Link>
              <Nav.Link as={LinkContainer} to="/meals">
                Meals
              </Nav.Link>
              <Nav.Link as={LinkContainer} to="/workouts">
                Workouts
              </Nav.Link>
              <Nav.Link as={LinkContainer} to="/profile">
                Profile
              </Nav.Link>
              <Nav.Link onClick={handleLogoutClick}>
                Logout
              </Nav.Link>
            </Nav>
          ) : (
            <Nav className="ms-auto">
              <Nav.Link as={LinkContainer} to="/login">
                Login
              </Nav.Link>
              <Nav.Link as={LinkContainer} to="/register">
                Register
              </Nav.Link>
            </Nav>
          )}
        </BootstrapNavbar.Collapse>
      </Container>
    </BootstrapNavbar>
  );
}

export default Navbar;


