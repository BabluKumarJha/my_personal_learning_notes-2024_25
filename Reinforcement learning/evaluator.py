import pickle as pkl
import gym
import numpy as np
import cv2

from sarsa import EPSILON

EPSILON = 0.1
ALPHA = 0.1
GAMMA = 0.9

cliffEnv = gym.make("CliffWalking-v0")
q_table = pkl.load(open('sarsa_q_table.pkl', 'rb'))
# q_table = pkl.load(open('q_learning_q_table.pkl', 'rb')) # now we can use this model self.


# Create a visual grid using OpenCV
def initialize_frame():
    width, height = 600, 200
    img = np.ones((height, width, 3), dtype=np.uint8) * 255
    margin_horizontal = 6
    margin_vertical = 2

    # Vertical lines
    for i in range(13):
        cv2.line(img, (49 * i + margin_horizontal, margin_vertical),
                 (49 * i + margin_horizontal, height - margin_vertical), (0, 0, 0), 1)

    # Horizontal lines
    for i in range(5):
        cv2.line(img, (margin_horizontal, 49 * i + margin_vertical),
                 (width - margin_horizontal, 49 * i + margin_vertical), (0, 0, 0), 1)

    # Cliff
    cv2.rectangle(img, (49 * 1 + margin_horizontal + 2, 49 * 3 + margin_vertical + 2),
                  (49 * 11 + margin_horizontal - 2, 49 * 4 + margin_vertical - 2), (255, 0, 255), -1)
    cv2.putText(img, "Cliff", (49 * 5 + margin_horizontal, 49 * 4 + margin_vertical - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    # Goal
    cv2.putText(img, "G", (49 * 11 + margin_horizontal + 10, 49 * 4 + margin_vertical - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

    return img

# Function to draw the agent
def put_agent(img, state):
    margin_horizontal = 6
    margin_vertical = 2
    row, column = np.unravel_index(state, shape=(4, 12))
    cv2.putText(img, "A", (49 * column + margin_horizontal + 10, 49 * (row + 1) + margin_vertical - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    return img


# ε-greedy policy function
def policy(state, epsilon=0.1):
    if np.random.rand() < epsilon:
        return np.random.randint(0, 4)
    return np.argmax(q_table[state])

NUM_EPISODES = 5
for episode in range(NUM_EPISODES):

    done = False
    total_reward = 0
    episode_length = 0
    # Initialize visuals and environment
    frame_base = initialize_frame()

    state = cliffEnv.reset()

    while not done:
        frame2 = put_agent(frame_base.copy(), state)
        cv2.imshow('Clif Walking', frame2)
        cv2.waitKey(250)
        action = policy(state, EPSILON)
        state, reward, done, _ = cliffEnv.step(action)
        


        episode_length +=1
        total_reward += reward
    print(f'Episode: {episode} | Episode Length: {episode_length} | Reward: {total_reward}')

cliffEnv.close()


pkl.dump(q_table, open('q_learning_q_table.pkl','wb'))