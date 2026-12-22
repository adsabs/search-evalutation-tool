import { Box, Flex, Icon, Text } from '@chakra-ui/react';
import { Link as RouterLink } from 'react-router-dom';
import { ScixAndTextLogo_H } from '../scix/ScixAndTextLogo-H';

// SciX's nav bar (nectar NavBar.tsx): black bar, white logo. Discipline and
// account menus arrive with the features that use them.
export function NavBar() {
  return (
    <Box as="nav" backgroundColor="gray.900" position="relative" zIndex="overlay">
      <Flex direction="row" alignItems="center" mx={4} my={2} gap={3}>
        <RouterLink to="/" aria-label="Search evaluation home">
          <Flex direction="column" alignItems="end">
            <Icon as={ScixAndTextLogo_H} width="6em" height="3em" color="gray.50" aria-hidden />
            <Text color="gray.100" fontSize="xs" mt={-3} whiteSpace="nowrap">
              search evaluation
            </Text>
          </Flex>
        </RouterLink>
      </Flex>
    </Box>
  );
}
