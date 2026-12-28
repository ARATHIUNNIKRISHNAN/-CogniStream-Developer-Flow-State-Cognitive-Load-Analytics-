import { useEffect, useState } from "react";
import {
  Card,
  Metric,
  Text,
  Title,
  Grid,
  Flex,
} from "@tremor/react";

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

function App() {
  const [analytics, setAnalytics] = useState(null);
  const [developerActivity, setDeveloperActivity] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/analytics")
      .then((response) => {
        if (!response.ok) throw new Error("API request failed");
        return response.json();
      })
      .then(setAnalytics)
      .catch((err) => setError(err.message));

    fetch("http://127.0.0.1:8000/developer-activity")
      .then((response) => {
        if (!response.ok) throw new Error("Developer activity request failed");
        return response.json();
      })
      .then(setDeveloperActivity)
      .catch((err) => setError(err.message));
  }, []);

  const totalEvents = analytics?.total_events || 0;

  const getPercentage = (count) =>
    totalEvents ? ((count / totalEvents) * 100).toFixed(1) : "0.0";

  const chartData = analytics
    ? [
        { source: "GitHub", events: analytics.github_events },
        { source: "Slack", events: analytics.slack_events },
        { source: "IDE", events: analytics.ide_events },
      ]
    : [];

  const developerChartData = developerActivity.map((developer) => ({
    developer: developer.developer_id,
    events: developer.total_events,
  }));

  const totalDeveloperEvents = developerActivity.reduce(
    (sum, developer) => sum + developer.total_events,
    0
  );

  const highestActivity = Math.max(
    0,
    ...developerActivity.map((developer) => developer.total_events)
  );

  const topDevelopers = developerActivity.filter(
    (developer) => developer.total_events === highestActivity
  );

  return (
    <main className="min-h-screen bg-slate-100 p-8">
      <Title>CogniStream</Title>
      <Text>Developer Flow-State & Cognitive Load Analytics</Text>

      <div className="mt-8">
        <Title>Developer Analytics Overview</Title>

        {error && <Text color="rose">Error: {error}</Text>}
        {!analytics && !error && <Text>Loading analytics...</Text>}

        {analytics && (
          <Grid numItems={1} numItemsSm={2} numItemsLg={3} className="gap-6 mt-4">
            <Card>
              <Text>GitHub Events</Text>
              <Metric>{analytics.github_events}</Metric>
              <Text>{getPercentage(analytics.github_events)}% of total events</Text>
            </Card>

            <Card>
              <Text>Slack Events</Text>
              <Metric>{analytics.slack_events}</Metric>
              <Text>{getPercentage(analytics.slack_events)}% of total events</Text>
            </Card>

            <Card>
              <Text>IDE Events</Text>
              <Metric>{analytics.ide_events}</Metric>
              <Text>{getPercentage(analytics.ide_events)}% of total events</Text>
            </Card>
          </Grid>
        )}

        {analytics && (
          <>
            <Card className="mt-8">
              <Text>Total Events</Text>
              <Metric>{analytics.total_events}</Metric>
            </Card>

            <Card className="mt-8">
              <Title>Event Distribution</Title>
              <Text>Events by source</Text>
              <div style={{ width: "100%", height: 300, marginTop: 20 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={chartData}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="source" />
                    <YAxis allowDecimals={false} />
                    <Tooltip />
                    <Bar dataKey="events" fill="#3b82f6" />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </Card>
          </>
        )}
      </div>

      <Card className="mt-8">
        <Title>Developer Activity Insights</Title>
        <Text>Total events by developer</Text>
        <div style={{ width: "100%", height: 300, marginTop: 20 }}>
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={developerChartData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="developer" />
              <YAxis allowDecimals={false} />
              <Tooltip />
              <Bar dataKey="events" fill="#16a34a" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </Card>

      <Card className="mt-8">
        <Title>Developer Comparison</Title>
        <Text>Compare developer activity levels</Text>

        <Grid numItems={1} numItemsSm={2} className="gap-4 mt-4">
          {developerActivity.map((developer) => (
            <Card key={developer.developer_id}>
              <Text>{developer.developer_id}</Text>
              <Metric>{developer.total_events} events</Metric>
              <Text>
                {totalDeveloperEvents
                  ? ((developer.total_events / totalDeveloperEvents) * 100).toFixed(1)
                  : 0}% of developer activity
              </Text>
            </Card>
          ))}
        </Grid>

        {developerActivity.length > 0 && (
          <Card className="mt-4">
            <Title>Highest Activity</Title>
            {topDevelopers.map((developer) => (
              <Text key={developer.developer_id}>
                {developer.developer_id} – {developer.total_events} events
              </Text>
            ))}
          </Card>
        )}
      </Card>

      <Card className="mt-8">
        <Flex>
          <Title>Project Status</Title>
          <Text color="emerald">Active</Text>
        </Flex>
        <Text className="mt-2">
          CogniStream analytics dashboard is connected to ClickHouse.
        </Text>
      </Card>
    </main>
  );
}

export default App;
