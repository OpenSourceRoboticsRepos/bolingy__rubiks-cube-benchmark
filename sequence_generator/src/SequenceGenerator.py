#!/usr/bin/env python
import sys
#sys.path.append('/home/bolingy/cube_benchmark/src/sequence_generator/srv')
from sequence_generator.srv import *
import rospy
import random

def get_random_sequence(req):
	trial_num = req.trial_num
	seq_length = req.seq_length	
	if trial_num < 1 and seq_length < 1:
		print('invalid service input: trial_num < 1 or seq_lengtb < 1')
		return None

	random.seed(9000 + trial_num)
	actions = ['F', 'F2', 'Fi',
				'B', 'B2', 'Bi',
				'U', 'U2', 'Ui',
				'D', 'D2', 'Di',
				'L', 'L2', 'Li',
				'R', 'R2', 'Ri']
	result = []
	for i in range(seq_length):
		result.append(actions[random.randint(0, 17)])
	print('created action sequence:')	
	print(' '.join(result))    
	return SequenceGeneratorResponse(result)

def sequence_generator_server():
    rospy.init_node('Sequence_Generator')
    s = rospy.Service('sequence_generator', SequenceGenerator, get_random_sequence)
    rospy.spin()

if __name__ == "__main__":
    sequence_generator_server()
