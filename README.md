# Robotic Manipulation Benchmark via Rubiks Cube

In this project, we propose two benchmarking protocols that evaluate the overall accuracy and dexterity of a robotic manipulation system through the use of a widespread puzzle -- the Rubik's cube. We propose to use the standard 3 by 3 Rubik's cube as our major benchmarking tool for the following reasons: 1. The task presents a number of major challenges in robotic manipulation. 2. The protocol requires only simple and easily obtainable hardware. 3. The process of solving a Rubik's cube is understood and even enjoyed by the general public, potentially making this benchmark more influential than others that are only interpretable by domain experts.

### Prerequisites

ROS and basic ros packages

### Running Sequence Generator

The sequence_genrator is a ROS service, given the length of the sequence, the sequence generator generates a sequence of [Rubik's cube actions](https://ruwix.com/the-rubiks-cube/notation/) for a robot to execute. To compile this package, [create a catkin workspace](http://wiki.ros.org/catkin/Tutorials/create_a_workspace), and move this package to the src folder in your workspace. Compile with the following commends

```
cd your_workspace
catkin_make
. ./devel/setup.bash
```

Generating action sequence is required in both of the protocols. To start the service:

```
roslaunch sequence_generator sequence_generator.launch
```

To acquire an action sequence:

```
rosservice call /sequence_generator num_of_rotation trial_numumber
```

Where num_of_rotation is an integer indicates the length of the acquiring sequence, and trial_number is an integer indicates the number of trial the robot is currently trying to attempt for a particular benchmark tier.

### Running cube state validator

This is a gui program that takes the current cube state and a sequence of actions as input. It will output the final cube state after taking these actions. This program help the experimenter to validate if the robot has successfully finished the benchmarking process or not.

To run the program:

```
python cube_state/get_state.py
```

Cube state is represented by color initials: O(range), R(ed), W(hite), Y(ellow), G(reen), B(lue). An example cube state input of a solved Rubik's cube is shown below:

![alt text](./img/input_example.png)

By clicking the "Read" button, the program will read in the input cube state.

<!--
## Deployment

Add additional notes about how to deploy this on a live system

## Built With

* [Dropwizard](http://www.dropwizard.io/1.0.2/docs/) - The web framework used
* [Maven](https://maven.apache.org/) - Dependency Management
* [ROME](https://rometools.github.io/rome/) - Used to generate RSS Feeds

## Contributing

Please read [CONTRIBUTING.md](https://gist.github.com/PurpleBooth/b24679402957c63ec426) for details on our code of conduct, and the process for submitting pull requests to us.

## Versioning

We use [SemVer](http://semver.org/) for versioning. For the versions available, see the [tags on this repository](https://github.com/your/project/tags). 

## Authors

* **Billie Thompson** - *Initial work* - [PurpleBooth](https://github.com/PurpleBooth)

See also the list of [contributors](https://github.com/your/project/contributors) who participated in this project.

## License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details

## Acknowledgments

* Hat tip to anyone whose code was used
* Inspiration
* etc -->
