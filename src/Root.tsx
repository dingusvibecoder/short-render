import React from 'react';
import {Composition} from 'remotion';
import {BoltVid} from './bolt/Full';
export const Root: React.FC = () => <Composition id="BoltVid" component={BoltVid} width={1080} height={1920} fps={30} durationInFrames={661} />;
