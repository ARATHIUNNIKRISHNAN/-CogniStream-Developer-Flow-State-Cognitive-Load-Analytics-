import {
  Card,
  Metric,
  Text,
  Title,
  Grid,
  Flex,
} from "@tremor/react";

function App() {
  return (
    <main className="min-h-screen bg-slate-100 p-8">

      <Title>CogniStream</Title>

      <Text>
        Developer Flow-State & Cognitive Load Analytics
      </Text>

      <div className="mt-8">
        <Title>Developer Analytics Overview</Title>

        <Grid numItems={1} numItemsSm={2} numItemsLg={3} className="gap-6 mt-4">

          <Card>
            <Text>GitHub Events</Text>
            <Metric>120</Metric>
            <Text>Mock developer events</Text>
          </Card>

          <Card>
            <Text>Slack Events</Text>
            <Metric>85</Metric>
            <Text>Mock communication events</Text>
          </Card>

          <Card>
            <Text>IDE Events</Text>
            <Metric>150</Metric>
            <Text>Mock coding activity events</Text>
          </Card>

        </Grid>
      </div>

      <Card className="mt-8">
        <Flex>
          <Title>Project Status</Title>
          <Text color="emerald">Active</Text>
        </Flex>
        <Text className="mt-2">
          CogniStream analytics dashboard is running.
        </Text>
      </Card>

    </main>
  );
}

export default App;
