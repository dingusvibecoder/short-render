import React from 'react';
import {Composition} from 'remotion';
import {ScrewVid} from './screw/Full';
export const Root: React.FC = () => <Composition id="ScrewVid" component={ScrewVid} width={1080} height={1920} fps={30} durationInFrames={444} />;
