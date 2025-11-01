import React, { useState, useEffect } from 'react';
import { Button, Card, Table, Modal, Form, Alert, Spinner, Row, Col } from 'react-bootstrap';
import api from '../../config/api';

function Meals() {
  const [meals, setMeals] = useState([]);
  const [foods, setFoods] = useState([]);
  const [showModal, setShowModal] = useState(false);
  const [showMealModal, setShowMealModal] = useState(false);
  const [formData, setFormData] = useState({
    meal_type: 'breakfast',
    consumed_at: new Date().toISOString().slice(0, 16)
  });
  const [mealItems, setMealItems] = useState([]);
  const [newItem, setNewItem] = useState({ food_item_id: '', quantity_grams: '' });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState([]);

  useEffect(() => {
    fetchMeals();
    fetchFoods();
  }, []);

  const fetchMeals = async () => {
    try {
      const response = await api.get('/meals/today/');
      setMeals(response.data);
    } catch (err) {
      setError('Failed to load meals');
    }
  };

  const fetchFoods = async () => {
    try {
      const response = await api.get('/foods/');
      setFoods(response.data);
    } catch (err) {
      console.error('Failed to load foods');
    }
  };

  const handleCreateMeal = async () => {
    try {
      setLoading(true);
      const payload = {
        ...formData,
        items: mealItems
      };
      await api.post('/meals/', payload);
      
      setShowMealModal(false);
      setMealItems([]);
      setSearchQuery('');
      setSearchResults([]);
      setFormData({ meal_type: 'breakfast', consumed_at: new Date().toISOString().slice(0, 16) });
      fetchMeals();
    } catch (err) {
      setError('Failed to create meal');
    } finally {
      setLoading(false);
    }
  };

  const handleSearchFoods = async () => {
    try {
      const response = await api.get(`/foods/search/?q=${searchQuery}`);
      setSearchResults(response.data);
    } catch (err) {
      console.error('Search failed');
    }
  };

  const handleAddItem = () => {
    setMealItems([...mealItems, newItem]);
    setNewItem({ food_item_id: '', quantity_grams: '' });
  };

  return (
    <div>
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h2>Meals</h2>
        <Button onClick={() => setShowMealModal(true)}>Add Meal</Button>
      </div>

      {error && <Alert variant="danger">{error}</Alert>}

      <Row>
        {meals.map(meal => (
          <Col md={6} key={meal.id} className="mb-3">
            <Card>
              <Card.Body>
                <Card.Title>{meal.meal_type}</Card.Title>
                <small>{new Date(meal.consumed_at).toLocaleString()}</small>
                <Table striped size="sm" className="mt-2">
                  <thead>
                    <tr>
                      <th>Food</th>
                      <th>Qty (g)</th>
                      <th>Cal</th>
                    </tr>
                  </thead>
                  <tbody>
                    {meal.items.map(item => (
                      <tr key={item.id}>
                        <td>{item.food_item.name}</td>
                        <td>{item.quantity_grams}</td>
                        <td>{item.calories.toFixed(1)}</td>
                      </tr>
                    ))}
                  </tbody>
                </Table>
                <p className="mb-0">
                  <strong>Total: {meal.total_calories?.toFixed(1)} cal</strong> | 
                  P: {meal.total_protein?.toFixed(1)}g | 
                  C: {meal.total_carbs?.toFixed(1)}g | 
                  F: {meal.total_fats?.toFixed(1)}g
                </p>
              </Card.Body>
            </Card>
          </Col>
        ))}
      </Row>

      {meals.length === 0 && (
        <Alert variant="info">No meals logged today. Add your first meal!</Alert>
      )}

      {/* Add Meal Modal */}
      <Modal show={showMealModal} onHide={() => setShowMealModal(false)} size="lg">
        <Modal.Header closeButton>
          <Modal.Title>Add Meal</Modal.Title>
        </Modal.Header>
        <Modal.Body>
          <Form>
            <Form.Group className="mb-3">
              <Form.Label>Meal Type</Form.Label>
              <Form.Select
                value={formData.meal_type}
                onChange={(e) => setFormData({ ...formData, meal_type: e.target.value })}
              >
                <option value="breakfast">Breakfast</option>
                <option value="lunch">Lunch</option>
                <option value="dinner">Dinner</option>
                <option value="snack">Snack</option>
              </Form.Select>
            </Form.Group>
            
            <Form.Group className="mb-3">
              <Form.Label>Date & Time</Form.Label>
              <Form.Control
                type="datetime-local"
                value={formData.consumed_at}
                onChange={(e) => setFormData({ ...formData, consumed_at: e.target.value })}
              />
            </Form.Group>

            <Form.Group className="mb-3">
              <Form.Label>Add Food Items</Form.Label>
              <div className="d-flex gap-2 mb-2">
                <Form.Control
                  type="text"
                  placeholder="Search food..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && handleSearchFoods()}
                />
                <Button onClick={handleSearchFoods}>Search</Button>
              </div>
              
              {searchResults.length > 0 && (
                <Form.Select
                  onChange={(e) => setNewItem({ ...newItem, food_item_id: e.target.value })}
                >
                  <option value="">Select food...</option>
                  {searchResults.map(food => (
                    <option key={food.id} value={food.id}>
                      {food.name} ({food.calories_per_100g} cal/100g)
                    </option>
                  ))}
                </Form.Select>
              )}
              
              <div className="d-flex gap-2 mt-2">
                <Form.Control
                  type="number"
                  placeholder="Quantity (g)"
                  value={newItem.quantity_grams}
                  onChange={(e) => setNewItem({ ...newItem, quantity_grams: e.target.value })}
                />
                <Button onClick={handleAddItem} variant="success">Add Item</Button>
              </div>
            </Form.Group>

            {mealItems.length > 0 && (
              <div className="mb-3">
                <h6>Meal Items:</h6>
                <ul>
                  {mealItems.map((item, idx) => {
                    const food = searchResults.find(f => f.id === parseInt(item.food_item_id));
                    return food ? (
                      <li key={idx}>
                        {food.name} - {item.quantity_grams}g 
                        ({(food.calories_per_100g * item.quantity_grams / 100).toFixed(1)} cal)
                        <Button
                          size="sm"
                          variant="link"
                          onClick={() => setMealItems(mealItems.filter((_, i) => i !== idx))}
                        >
                          Remove
                        </Button>
                      </li>
                    ) : null;
                  })}
                </ul>
              </div>
            )}
          </Form>
        </Modal.Body>
        <Modal.Footer>
          <Button variant="secondary" onClick={() => setShowMealModal(false)}>
            Cancel
          </Button>
          <Button variant="primary" onClick={handleCreateMeal} disabled={loading || mealItems.length === 0}>
            {loading ? 'Creating...' : 'Create Meal'}
          </Button>
        </Modal.Footer>
      </Modal>
    </div>
  );
}

export default Meals;

