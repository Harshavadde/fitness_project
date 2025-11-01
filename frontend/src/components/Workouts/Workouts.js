import React, { useState, useEffect } from 'react';
import { Button, Card, Table, Modal, Form, Alert, Row, Col } from 'react-bootstrap';
import api from '../../config/api';

function Workouts() {
  const [workouts, setWorkouts] = useState([]);
  const [workoutTypes, setWorkoutTypes] = useState([]);
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({
    workout_type_id: '',
    duration_minutes: '',
    calories_burned: '',
    performed_at: new Date().toISOString().slice(0, 16)
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchWorkouts();
    fetchWorkoutTypes();
  }, []);

  const fetchWorkouts = async () => {
    try {
      const response = await api.get('/workouts/today/');
      setWorkouts(response.data);
    } catch (err) {
      setError('Failed to load workouts');
    }
  };

  const fetchWorkoutTypes = async () => {
    try {
      const response = await api.get('/workout-types/');
      setWorkoutTypes(response.data);
    } catch (err) {
      console.error('Failed to load workout types');
    }
  };

  const handleCreateWorkout = async (e) => {
    e.preventDefault();
    try {
      setLoading(true);
      await api.post('/workouts/', formData);
      setShowModal(false);
      setFormData({
        workout_type_id: '',
        duration_minutes: '',
        calories_burned: '',
        performed_at: new Date().toISOString().slice(0, 16)
      });
      fetchWorkouts();
    } catch (err) {
      setError('Failed to create workout');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  return (
    <div>
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h2>Workouts</h2>
        <Button onClick={() => setShowModal(true)}>Add Workout</Button>
      </div>

      {error && <Alert variant="danger">{error}</Alert>}

      <Row>
        {workouts.map(workout => (
          <Col md={6} key={workout.id} className="mb-3">
            <Card>
              <Card.Body>
                <Card.Title>{workout.workout_type.name}</Card.Title>
                <p className="mb-1">Duration: {workout.duration_minutes} minutes</p>
                <p className="mb-1">Calories Burned: {workout.calories_burned} cal</p>
                <p className="mb-0">
                  <small>{new Date(workout.performed_at).toLocaleString()}</small>
                </p>
                {workout.notes && (
                  <p className="mt-2 mb-0">
                    <small>{workout.notes}</small>
                  </p>
                )}
              </Card.Body>
            </Card>
          </Col>
        ))}
      </Row>

      {workouts.length === 0 && (
        <Alert variant="info">No workouts logged today. Add your first workout!</Alert>
      )}

      {/* Add Workout Modal */}
      <Modal show={showModal} onHide={() => setShowModal(false)}>
        <Modal.Header closeButton>
          <Modal.Title>Add Workout</Modal.Title>
        </Modal.Header>
        <Form onSubmit={handleCreateWorkout}>
          <Modal.Body>
            <Form.Group className="mb-3">
              <Form.Label>Workout Type</Form.Label>
              <Form.Select
                name="workout_type_id"
                value={formData.workout_type_id}
                onChange={handleChange}
                required
              >
                <option value="">Select workout type...</option>
                {workoutTypes.map(wt => (
                  <option key={wt.id} value={wt.id}>
                    {wt.name} (~{wt.calories_per_hour} cal/hr)
                  </option>
                ))}
              </Form.Select>
            </Form.Group>
            
            <Form.Group className="mb-3">
              <Form.Label>Duration (minutes)</Form.Label>
              <Form.Control
                type="number"
                name="duration_minutes"
                value={formData.duration_minutes}
                onChange={handleChange}
                required
                min="1"
              />
            </Form.Group>

            <Form.Group className="mb-3">
              <Form.Label>Calories Burned</Form.Label>
              <Form.Control
                type="number"
                name="calories_burned"
                value={formData.calories_burned}
                onChange={handleChange}
                required
                min="1"
              />
            </Form.Group>

            <Form.Group className="mb-3">
              <Form.Label>Date & Time</Form.Label>
              <Form.Control
                type="datetime-local"
                name="performed_at"
                value={formData.performed_at}
                onChange={handleChange}
                required
              />
            </Form.Group>
          </Modal.Body>
          <Modal.Footer>
            <Button variant="secondary" onClick={() => setShowModal(false)}>
              Cancel
            </Button>
            <Button variant="primary" type="submit" disabled={loading}>
              {loading ? 'Creating...' : 'Add Workout'}
            </Button>
          </Modal.Footer>
        </Form>
      </Modal>
    </div>
  );
}

export default Workouts;


