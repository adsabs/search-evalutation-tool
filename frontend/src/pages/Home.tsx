import { Alert, AlertIcon, Box, Heading, Spinner, Text } from '@chakra-ui/react';
import { useConfig } from '../useConfig';

// Start page. For now it shows that the page reached the service; the search
// box replaces this once the experiment loop lands.
export function Home() {
  const { data, error, isLoading } = useConfig();
  return (
    <Box mt={10}>
      <Heading size="lg">Search evaluation</Heading>
      <Text mt={2} color="gray.600">
        Compare, rate and rank SciX search results.
      </Text>
      <Box mt={6}>
        {isLoading && <Spinner aria-label="Connecting to the service" />}
        {error instanceof Error && (
          <Alert status="error">
            <AlertIcon />
            Can't reach the service: {error.message}
          </Alert>
        )}
        {data && (
          <Text fontSize="sm" color="gray.500">
            Connected to {data.service} {data.version}
          </Text>
        )}
      </Box>
    </Box>
  );
}
