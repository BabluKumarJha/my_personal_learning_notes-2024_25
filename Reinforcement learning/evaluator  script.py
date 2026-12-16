import cv2
import gym
import tensorflow as tf
from keras.models import load_model

# 🎮 Initialize the CartPole environment with RGB rendering
env = gym.make('CartPole-v1', render_mode='rgb_array')

# 🧠 Load the trained Q-network model
q_net = load_model("q_learning_q_net")

# 🎯 Epsilon value for exploration (set to 0 for pure exploitation during evaluation)
EPSILON = 0.0


# 🕹️ Define the policy function with optional exploration
def policy(state, explore=0.0):
    """
    Selects an action using epsilon-greedy strategy.

    Args:
        state (tf.Tensor): Current state tensor.
        explore (float): Probability of choosing a random action.

    Returns:
        tf.Tensor: Selected action.
    """
    if tf.random.uniform(()) < explore:
        return tf.random.uniform((), minval=0, maxval=2, dtype=tf.int32)
    return tf.argmax(q_net(state)[0], output_type=tf.int32)


# 🎥 Run evaluation episodes
for episode in range(5):
    done = False

    # Reset environment and handle Gym's new API
    obs = env.reset()
    if isinstance(obs, tuple):  # Gym >= 0.26 returns (obs, info)
        obs = obs[0]
    state = tf.convert_to_tensor([obs], dtype=tf.float32)

    while not done:
        # Render the current frame
        frame = env.render()
        cv2.imshow('CartPole', frame)
        cv2.waitKey(1)  # Correct usage with capital 'K'

        # Select action and step through environment
        action = policy(state, EPSILON)
        obs, reward, terminated, truncated, info = env.step(action.numpy())
        done = terminated or truncated

        # Update state
        state = tf.convert_to_tensor([obs], dtype=tf.float32)

# 🧹 Cleanup
env.close()
cv2.destroyAllWindows()