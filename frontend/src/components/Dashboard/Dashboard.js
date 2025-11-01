import React, { useState, useEffect } from 'react';
import { Row, Col, Card, Spinner, ProgressBar } from 'react-bootstrap';
import api from '../../config/api';

function Dashboard() {
  const [stats, setStats] = useState(null);
  const [weeklyAnalysis, setWeeklyAnalysis] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      const [statsRes, weeklyRes] = await Promise.all([
        api.get('/summaries/dashboard_stats/'),
        api.get('/summaries/weekly_analysis/')
      ]);
      setStats(statsRes.data);
      setWeeklyAnalysis(weeklyRes.data);
    } catch (err) {
      setError('Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="text-center mt-5">
        <Spinner animation="border" variant="primary" />
      </div>
    );
  }

  if (error) {
    return <div className="alert alert-danger">{error}</div>;
  }

  const todayProgress = stats?.today ? 
    (stats.today.net_calories / stats.today.goal * 100) : 0;

  return (
    <div>
      <h2 className="mb-4">Dashboard</h2>
      
      <Row className="mb-4">
        <Col md={6} className="mb-3">
          <Card>
            <Card.Body>
              <Card.Title>Today's Calories</Card.Title>
              <div className="my-3">
                <ProgressBar 
                  now={todayProgress} 
                  variant={stats?.today?.goal_met ? 'success' : 'warning'}
                  className="mb-2"
                />
                <div className="d-flex justify-content-between">
                  <span>Net: {stats?.today?.net_calories || 0} cal</span>
                  <span>Goal: {stats?.today?.goal || 0} cal</span>
                </div>
              </div>
              <p className="mb-0">
                Consumed: {stats?.today?.calories_consumed || 0} cal | 
                Burned: {stats?.today?.calories_burned || 0} cal
              </p>
            </Card.Body>
          </Card>
        </Col>
        
        <Col md={6} className="mb-3">
          <Card>
            <Card.Body>
              <Card.Title>This Week</Card.Title>
              <p className="fs-3 mb-0">{stats?.this_week?.goal_met_days || 0}/7 days</p>
              <small className="text-muted">Goals met</small>
            </Card.Body>
          </Card>
        </Col>
      </Row>

      {weeklyAnalysis && (
        <Row className="mb-4">
          <Col md={12}>
            <Card>
              <Card.Body>
                <Card.Title>Weekly Analysis</Card.Title>
                <Row>
                  <Col md={3}>
                    <h5>Average Daily</h5>
                    <p>Calories: {weeklyAnalysis.avg_daily_calories?.toFixed(0) || 0}</p>
                    <p>Protein: {weeklyAnalysis.avg_daily_protein?.toFixed(1) || 0}g</p>
                    <p>Carbs: {weeklyAnalysis.avg_daily_carbs?.toFixed(1) || 0}g</p>
                    <p>Fats: {weeklyAnalysis.avg_daily_fats?.toFixed(1) || 0}g</p>
                  </Col>
                  <Col md={3}>
                    <h5>Weekly Totals</h5>
                    <p>Consumed: {weeklyAnalysis.total_calories_consumed?.toFixed(0) || 0} cal</p>
                    <p>Burned: {weeklyAnalysis.total_calories_burned?.toFixed(0) || 0} cal</p>
                    <p>Net: {weeklyAnalysis.net_calories?.toFixed(0) || 0} cal</p>
                  </Col>
                  <Col md={3}>
                    <h5>Trends</h5>
                    <p>Calories: {weeklyAnalysis.trends?.calories?.increasing ? '↑' : '↓'} 
                       {weeklyAnalysis.trends?.calories?.change?.toFixed(0) || 0} cal
                    </p>
                    <p>Protein: {weeklyAnalysis.trends?.protein?.increasing ? '↑' : '↓'} 
                       {weeklyAnalysis.trends?.protein?.change?.toFixed(1) || 0}g
                    </p>
                  </Col>
                  <Col md={3}>
                    <h5>Progress</h5>
                    <p>Goal met: {weeklyAnalysis.goal_met_days} days</p>
                  </Col>
                </Row>
              </Card.Body>
            </Card>
          </Col>
        </Row>
      )}
    </div>
  );
}

export default Dashboard;


