class Solution {
    public boolean isRobotBounded(String instructions) {
        int[] robot_position = new int[]{0, 0};
        int robot_X = 0;
        int robot_Y = 1;

        for (int i = 0; i < instructions.length(); i++) {
            char instruction = instructions.charAt(i);
            if (instruction == 'G') {
                robot_position[0] += robot_X;
                robot_position[1] += robot_Y;
            } else if (instruction == 'L') {
                int old_robot_X = robot_X;
                robot_X=  -robot_Y;
                robot_Y = old_robot_X;
            } else if (instruction == 'R') {
                int old_robot_X = robot_X;
                robot_X =  robot_Y;
                robot_Y = -old_robot_X;
            } else {
                
            }
        }

        if (robot_position[0] == 0 && robot_position[1] == 0) {
            return true;
        }

        if (!(robot_X == 0 && robot_Y == 1)) {
            return true;
        }
        return false;
    }
}
